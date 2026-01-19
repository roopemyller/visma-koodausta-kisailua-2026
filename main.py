from api_client import ApiClient
import json
from pathlib import Path
import os

# Serialize objects to JSON
def serialize(obj):
    if hasattr(obj, '__dict__'):
        return {k: serialize(v) for k, v in obj.__dict__.items()}
    elif isinstance(obj, list):
        return [serialize(item) for item in obj]
    else:
        return obj

API_KEY: str = "emkm3cjzqfujufnic1vajlqvv72z84r1"
BASE_URL: str = "https://simulationlogger.mustachecorp.com/api"

# Save debug JSON for each iteration
def dump_programs(programs, iteration):
    Path("debug").mkdir(exist_ok=True)
    filename = f"debug/programs_iteration_{iteration}.json"
    with open(filename, "w") as f:
        json.dump(serialize(programs), f, indent=2)

def main():
    client = ApiClient(BASE_URL, API_KEY)
    programs = client.begin_attempt(14, "roope")  # starting budget

    # Print only agent names and budgets
    for program in programs:
        print(f"Program: {program.name}")
        for agent in program.agents:
            print(f"START  Agent: {agent.name}, Budget: {agent.budget}")

    

    for iteration in range (client.requested_clock_cycles):
        #os.system('cls' if os.name == 'nt' else 'clear')  # clear terminal output
        print(f"--- Iteration {iteration} ---")

        
        # Build: for each program, for each layer, sum of all payloads and first agent
        layer_info = []
        for program in programs:
            layer_dict = {}
            for agent in program.agents:
                layer_dict.setdefault(agent.layer, []).append(agent)
            
            layer_data = {}
            for layer, agents in layer_dict.items():
                # Sort alphabetically to find the first agent
                sorted_agents = sorted(agents, key=lambda a: a.name)
                first_agent = sorted_agents[0]
                # Sum all payloads on this layer
                total_payload = sum(agent.payloadStrength for agent in agents)
                layer_data[layer] = {
                    'first_agent': first_agent,
                    'total_payload': total_payload
                }
            layer_info.append(layer_data)

        # Apply attacks between programs
        if len(programs) == 2:
            # For each layer in each program, find closest target in opposing program
            for prog_idx, target_prog_idx in [(0, 1), (1, 0)]:
                attacking_layers = layer_info[prog_idx]
                defending_layers = layer_info[target_prog_idx]
                
                if not defending_layers:
                    continue
                
                # For each attacking layer, find the closest defending layer
                for attack_layer, attack_data in attacking_layers.items():
                    # Find closest defending layer
                    min_distance = float('inf')
                    closest_layer = None
                    
                    for defend_layer in defending_layers.keys():
                        distance = abs(attack_layer - defend_layer)
                        if distance < min_distance:
                            min_distance = distance
                            closest_layer = defend_layer
                    
                    if closest_layer is not None:
                        # Attack the alphabetically first agent on the closest layer
                        target_agent = defending_layers[closest_layer]['first_agent']
                        target_agent.budget -= attack_data['total_payload']


        # Remove agents whose budget reached 0 or less
        for program in programs:
            program.agents = [agent for agent in program.agents if agent.budget > 0]


        # Remove empty programs
        programs = [program for program in programs if program.agents]

        # Dump debug file for this iteration
        dump_programs(programs, iteration)

        # Print only agent names and budgets
        for program in programs:
            print(f"Program: {program.name}")
            for agent in program.agents:
                print(f"  Agent: {agent.name}, Budget: {agent.budget}")

        # Send all programs to API
        result = client.post_answer(programs)
        print(f"Success: {result.success}, Completed: {result.completed}, Message: {result.message}")

        # Stop conditions
        if result.message == "You can stop now":
            break
        if result.message == "True" and result.completed == "True":
            break

if __name__ == "__main__":
    main()
