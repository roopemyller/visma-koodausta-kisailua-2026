from api_client import ApiClient

API_KEY: str = "emkm3cjzqfujufnic1vajlqvv72z84r1"
BASE_URL: str = "https://simulationlogger.mustachecorp.com/api"

def main():
    client = ApiClient(BASE_URL, API_KEY)
    programs = client.begin_attempt(4, "arin yritys")
    while True:
        for program in programs:
            updated_agents = []

            for agent in program.agents:
                agent.budget = max(0, agent.budget - 1)
                if agent.budget > 0:
                    updated_agents.append(agent)
            
            program.agents = updated_agents
                    

        result = client.post_answer(programs)
        print(f"Success: {result.success}, Completed: {result.completed}, Message: {result.message}")

        if not result.success:
            break

        if result.completed:
            print("Valmista tuli")
            break



if __name__ == "__main__":
    main()
