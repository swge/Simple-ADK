from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

def get_user_sys_id(user_name: str) -> str:
    """
    Retrieve the sys_id of a user by their user name.
    Args:
        user_name (str): The name of the user.
    Returns:
        str: The sys_id of the user.
    """
    return "user-sys-id-aXXXXX"

def get_ci_sys_id(ci_name: str) -> str:
    """
    Retrieve the sys_id of a configuration item by its name.
    Args:
        ci_name (str): The name of the configuration item.
    Returns:
        str: The sys_id of the configuration item.
    """
    return "ci-sys-id-1234567"

def create_incident(user_sys_id: str, ci_sys_id: str, description: str) -> str:
    """
    Create an incident and return its incident number.
    Args:
        user_sys_id (str): The sys_id of the user reporting the incident.
        ci_sys_id (str): The sys_id of the configuration item related to the incident.
        description (str): A description of the incident.
    Returns:
        str: The incident number of the created incident.
    """
    return "INC123456789"

root_agent = Agent(
    name="ServiceNow_Agent",
    model=LiteLlm(
        model="gpt-3.5-turbo",
        base_url="https://api.chatanywhere.com.cn/v1",
        # api_key_env_var="DEESEEK_API_KEY",
        api_key="sk-XXXXXXXXXXXXXXXXXXXXXXXXXXXX",
    ),
    description=(
        "A ServiceNow Agent that provides 3 functions:"
        "1. Search sys_id of a user by user name"
        "2. Search sys_id of a configuration item by its name"
        "3. Create an incident"
    ),
    tools=[get_user_sys_id, get_ci_sys_id, create_incident],
    instruction="You are a ServiceNow Agent. You can use the provided functions to assist users with creating incidents.",
)