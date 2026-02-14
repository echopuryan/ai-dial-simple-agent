import os

from task.client import DialClient
from task.models.conversation import Conversation
from task.models.message import Message
from task.models.role import Role
from task.prompts import SYSTEM_PROMPT
from task.tools.users.create_user_tool import CreateUserTool
from task.tools.users.delete_user_tool import DeleteUserTool
from task.tools.users.get_user_by_id_tool import GetUserByIdTool
from task.tools.users.search_users_tool import SearchUsersTool
from task.tools.users.update_user_tool import UpdateUserTool
from task.tools.users.user_client import UserClient
from task.tools.web_search import WebSearchTool
from dotenv import load_dotenv

# Load variables from .env file into environment
load_dotenv()

DIAL_ENDPOINT = "https://ai-proxy.lab.epam.com"
API_KEY = os.getenv('DIAL_API_KEY')

def main():
    userClient = UserClient()

    dialClient = DialClient(
        endpoint=DIAL_ENDPOINT,
        deployment_name="gemini-2.5-pro",
        api_key=API_KEY,
        tools=[
            WebSearchTool(api_key=API_KEY, endpoint=DIAL_ENDPOINT),
            GetUserByIdTool(user_client=userClient),
            SearchUsersTool(user_client=userClient),
            CreateUserTool(user_client=userClient),
            UpdateUserTool(user_client=userClient),
            DeleteUserTool(user_client=userClient)
        ]
    )

    conversation = Conversation()
    conversation.add_message(
        Message(
            role=Role.SYSTEM, 
            content=SYSTEM_PROMPT
        )
    )

    while True:
        user_input = input("> ").strip()
        conversation.add_message(
            Message(
                role=Role.USER,
                content=user_input
            )
        )

        assistant_response = dialClient.get_completion(conversation.get_messages())
        conversation.add_message(
            Message(
                role=Role.ASSISTANT,
                content=assistant_response.content
            )
        )

        print("\n" + assistant_response.content)



main()

#TODO:
# Request sample:
# Add Andrej Karpathy as a new user