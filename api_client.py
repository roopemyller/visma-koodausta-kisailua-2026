import json
from dataclasses import dataclass

import requests


@dataclass
class Agent(object):
    """
    Parsed form of the API data for an agent.

    Editing this class is discouraged as it is needed for posting answers back to the API.
    """

    name: str
    budget: int
    autoPatchRate: int
    payloadStrength: int
    queryFrequency: int
    responseTime: int
    contextLimit: int
    contextRefreshRate: int
    tokenCount: int
    firewallLayering: int
    resilience: int
    layer: int
    target: int
    targetPlatform: int
    detectionScope: int
    deploymentAgility: int
    engagementProtocol: int
    trait: int


@dataclass
class Program(object):
    """
    Parsed form of the API data for a program.

    Editing this class is discouraged as it is needed for posting answers back to the API.
    """

    name: str
    color: str
    agents: list[Agent]


class ComplexEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, Agent) or isinstance(obj, Program):
            return obj.__dict__
        return super().default(obj)


class ApiClient(object):
    """
    Client for interacting with the API.

    Attributes
    ----------
    requested_clock_cycles : int | None
        Number of clock cycles requested for the current attempt.
    attempt_id : str | None
        ID of the current attempt.
    level_id : int | None
        ID of the level for the current attempt.
    """

    __base_url: str
    __api_key: str
    __headers: dict[str, str]
    __clock_cycle: int
    __attempt_name: str

    requested_clock_cycles: int | None = None
    attempt_id: str | None = None
    level_id: int | None = None

    class AnswerResponse:
        """
        Response from posting an answer to the API.

        Attributes
        ----------
        success : bool
            Whether the answer was accepted.
        completed : bool
            Whether the attempt is completed.
        message : str | None
            Message from API if answer was not accepted.
        """

        success: bool
        completed: bool
        message: str | None

        def __init__(self, success: bool, completed: bool, message: str | None = None):
            self.success = success
            self.completed = completed
            self.message = message

    def __init__(self, base_url, api_key):
        self.__base_url = base_url
        self.__api_key = api_key
        self.__headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }

    def begin_attempt(self, level_id: int, attempt_name: str) -> list[Program]:
        """
        Begins an attempt for the specified level.

        Parameters
        ----------
        level_id : int
            The id of the level to begin an attempt for.
        attempt_name : str
            Name of the attempt. Helps identify attempts in the UI.

        Returns
        -------
        list[Program]
            The list of programs for the level.

        Raises
        ------
        Exception
            If the attempt could not be started.
        """

        response = requests.get(self.__base_url + f"/levels/{level_id}", headers=self.__headers)

        if response.status_code != 200:
            raise Exception(f"Failed to begin attempt: {response.status_code} '{response.text}'")

        json_data = response.json()
        self.attempt_id = json_data["attempt"]
        self.requested_clock_cycles = json_data["requestedClockCycles"]
        self.level_id = level_id
        self.__clock_cycle = 1
        self.__attempt_name = attempt_name

        programs: list[Program] = []
        for program_data in json_data["programs"]:
            agents: list[Agent] = []
            for agent_data in program_data["agents"]:
                agent = Agent(
                    name=agent_data["name"],
                    budget=agent_data["budget"],
                    autoPatchRate=agent_data["autoPatchRate"],
                    payloadStrength=agent_data["payloadStrength"],
                    queryFrequency=agent_data["queryFrequency"],
                    responseTime=agent_data["responseTime"],
                    contextLimit=agent_data["contextLimit"],
                    contextRefreshRate=agent_data["contextRefreshRate"],
                    tokenCount=agent_data["tokenCount"],
                    firewallLayering=agent_data["firewallLayering"],
                    resilience=agent_data["resilience"],
                    layer=agent_data["layer"],
                    target=agent_data["target"],
                    targetPlatform=agent_data["targetPlatform"],
                    detectionScope=agent_data["detectionScope"],
                    deploymentAgility=agent_data["deploymentAgility"],
                    engagementProtocol=agent_data["engagementProtocol"],
                    trait=agent_data["trait"]
                )
                agents.append(agent)

            program = Program(program_data["name"], program_data["color"], agents)
            programs.append(program)

        return programs

    def post_answer(self, answer: list[Program]) -> AnswerResponse:
        """
        Posts an answer for the current attempt.

        Parameters
        ----------
        answer : list[Program]
            List of programs representing the answer.

        Returns
        -------
        AnswerResponse
            Parsed response from the API.

        Raises
        ------
        Exception
            If no attempt has been started.

        ValueError
            If no answer is provided.
        """

        if self.attempt_id is None or self.requested_clock_cycles is None or self.level_id is None:
            raise Exception("No attempt started. Run 'begin_attempt' first.")

        #if not answer:
        #    raise ValueError("No answer provided.")

        answer_data = {
            "id": self.attempt_id,
            "name": self.__attempt_name,
            "clockCycle": self.__clock_cycle,
            "programs": answer
        }

        response = requests.post(self.__base_url + f"/levels/{self.level_id}/attempts",
                                 data=json.dumps(answer_data, cls=ComplexEncoder),
                                 headers=self.__headers)

        result = self.AnswerResponse(success=response.status_code == 201,
                                     completed=response.status_code == 201 and self.__clock_cycle == self.requested_clock_cycles,
                                     message=response.text if response.status_code != 201 else None)

        self.__clock_cycle += 1

        return result
