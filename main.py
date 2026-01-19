<<<<<<< HEAD
﻿from api_client import ApiClient, ComplexEncoder
import json
from pathlib import Path
=======
﻿from api_client import ApiClient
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
>>>>>>> ff65e04 (7 meni läpi)

API_KEY: str = "emkm3cjzqfujufnic1vajlqvv72z84r1"
BASE_URL: str = "https://simulationlogger.mustachecorp.com/api"

<<<<<<< HEAD
def dump_programs(programs, cycle):
    Path("debug").mkdir(exist_ok=True)

    filename = f"debug/programs_cycle_{cycle}.json"
    with open(filename, "w") as f:
        json.dump(
            programs,
            f,
            cls=ComplexEncoder,
            indent=2
        )

def main():
    client = ApiClient(BASE_URL, API_KEY)
    programs = client.begin_attempt(4, "arin yritys")

    cycle = 1

    while True:
        print(f"\n--- Cycle {cycle} ---")

        for program in programs:
            updated_agents = []

            for agent in program.agents:
                agent.budget = max(0, agent.budget - 1)
                if agent.budget > 0:
                    updated_agents.append(agent)
            
            program.agents = updated_agents
            dump_programs(programs, cycle)
                    
=======
# Save debug JSON for each iteration
def dump_programs(programs, iteration):
    Path("debug").mkdir(exist_ok=True)
    filename = f"debug/programs_iteration_{iteration}.json"
    with open(filename, "w") as f:
        json.dump(serialize(programs), f, indent=2)

def main():
    client = ApiClient(BASE_URL, API_KEY)
    programs = client.begin_attempt(8, "henri")  # starting budget

    iteration = 0

    while True:
        os.system('cls' if os.name == 'nt' else 'clear')  # clear terminal output
        print(f"--- Iteration {iteration} ---")

        for program in programs:
            # Group agents by layer
            layers = {}
            for agent in program.agents:
                layers.setdefault(agent.layer, []).append(agent)
>>>>>>> ff65e04 (7 meni läpi)

            # Deduct budget sequentially per layer (RULE 10)
            for layer_num in layers:
                layer_agents = sorted(layers[layer_num], key=lambda a: a.name)
                for agent in layer_agents:
                    if agent.budget > 0:
                        agent.budget -= 2
                        break  # only first alphabetical agent loses budget

            # Remove agents whose budget reached 0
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
        if programs:
            result = client.post_answer(programs)
            print(f"Success: {result.success}, Completed: {result.completed}, Message: {result.message}")

            # Stop conditions
            if result.message == "You can stop now":
                break
            if result.message == "True" and result.completed == "True":
                break
        else:
            print("No programs with agents left. Exiting.")
            break

<<<<<<< HEAD
        if result.completed:
            print("Valmista tuli")
            break
        
        cycle += 1


=======
        iteration += 1
>>>>>>> ff65e04 (7 meni läpi)

if __name__ == "__main__":
    main()
