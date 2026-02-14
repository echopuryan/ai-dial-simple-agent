from typing import Any

from task.tools.users.base import BaseUserServiceTool


class SearchUsersTool(BaseUserServiceTool):

    @property
    def name(self) -> str:
        return "search_users"

    @property
    def description(self) -> str:
        return "Tool for searching users based on provided criteria. It takes user attributes such as name, surname, email, and gender as input and returns a list of users matching the criteria."

    @property
    def input_schema(self) -> dict[str, Any]:
        return {
            "type": "object",
            "properties": {
                "name": {
                    "type": "string",
                    "description": "The name of the user to search for"
                },
                "surname": {
                    "type": "string",
                    "description": "The surname of the user to search for"
                },
                "email": {
                    "type": "string",
                    "description": "The email of the user to search for"
                },
                "gender": {
                    "type": "string",
                    "description": "The gender of the user to search for"
                }
            },
            "required": []
        }

    def execute(self, arguments: dict[str, Any]) -> str:
        try:
            return self._user_client.search_users(**arguments)
        except Exception as e:
            return f"Error while searching users: {str(e)}"
