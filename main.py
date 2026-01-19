from api_client import ApiClient

API_KEY: str = "YOUR_TEAMS_TOKEN_HERE"
BASE_URL: str = "https://simulationlogger.mustachecorp.com/api"

def main():
    client = ApiClient(BASE_URL, API_KEY)
    programs = client.begin_attempt(0, "My First Attempt")
    result = client.post_answer(programs)
    print(f"Success: {result.success}, Completed: {result.completed}, Message: {result.message}")


if __name__ == "__main__":
    main()
