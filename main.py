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
    programs = client.begin_attempt(12, "roope")  # starting budget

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
            # Each program's layers attack the other program's alphabetically first agent
            for prog_idx, target_prog_idx in [(0, 1), (1, 0)]:
                attacking_layers = layer_info[prog_idx]
                defending_layers = layer_info[target_prog_idx]
                
                if not defending_layers:
                    continue
                
                # Find the alphabetically first agent across all layers in the defending program
                all_first_agents = [data['first_agent'] for data in defending_layers.values()]
                target_agent = sorted(all_first_agents, key=lambda a: a.name)[0]
                
                # Sum all payloads from all layers in the attacking program
                total_damage = sum(data['total_payload'] for data in attacking_layers.values())
                
                target_agent.budget -= total_damage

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
