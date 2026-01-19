from api_client import ApiClient

import json

def serialize(obj):
    if hasattr(obj, '__dict__'):
        return {k: serialize(v) for k, v in obj.__dict__.items()}
    elif isinstance(obj, list):
        return [serialize(item) for item in obj]
    else:
        return obj

API_KEY: str = "emkm3cjzqfujufnic1vajlqvv72z84r1"
BASE_URL: str = "https://simulationlogger.mustachecorp.com/api"

def main():
    client = ApiClient(BASE_URL, API_KEY)
    programs = client.begin_attempt(5, "roope", )
    print(programs)
    for program in programs:
        for agent in program.agents:

            print(f"START VALUES: Agent: {agent.name}, Budget: {agent.budget}")

    for i in range(10):
        print(f"\n--- Iteration {i} ---")
        for program in programs:
            for agent in program.agents:
                agent.budget -= 1  # Decrease budget by 1 each iteration

        # if agents budgets is 0, remove it from the program

        for program in programs:
            for agent in program.agents[:]:
                print(f"Agent: {agent.name}, Budget: {agent.budget}")
                if agent.budget <= 0:
                    # remove budget from the agent
                    program.agents.remove(agent)


        programs = [program for program in programs if len(program.agents) > 0]

        print(json.dumps(serialize(programs), indent=2))
        result = client.post_answer(programs)
        print(f"Success: {result.success}, Completed: {result.completed}, Message: {result.message}")
        if result.message == "You can stop now":
            break
        if result.message == "True" and result.completed == "True":
            break


if __name__ == "__main__":
    main()
