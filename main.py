from api_client import ApiClient, ComplexEncoder
import json
from pathlib import Path

API_KEY: str = "emkm3cjzqfujufnic1vajlqvv72z84r1"
BASE_URL: str = "https://simulationlogger.mustachecorp.com/api"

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
                    

        result = client.post_answer(programs)
        print(f"Success: {result.success}, Completed: {result.completed}, Message: {result.message}")

        if not result.success:
            break

        if result.completed:
            print("Valmista tuli")
            break
        
        cycle += 1



if __name__ == "__main__":
    main()
