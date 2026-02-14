from typing import Any

from task.tools.users.base import BaseUserServiceTool


class GetUserByIdTool(BaseUserServiceTool):

    @property
    def name(self) -> str:
        return "get_user_by_id"

    @property
    def description(self) -> str:
        return "Tool for retrieving user information by ID. It takes a user ID as input and returns the corresponding user's details, including name and email. If the user is not found, it returns an appropriate error message."

    @property
    def input_schema(self) -> dict[str, Any]:
        return {
            "type": "object",
            "properties": {
                "id": {
                    "type": "integer",
                    "description": "The unique identifier of the user to be retrieved"
                }
            },
            "required": ["id"]
        }

    def execute(self, arguments: dict[str, Any]) -> str:
        id = arguments.get("id")
        if id is None:
            return "Error: 'id' is required to retrieve user information."
        try:
            user = self._user_client.get_user(id)
            if user:
                return f"User found: ID: {user.id}, Name: {user.name}, Email: {user.email}"
            else:
                return f"User with ID: {id} not found."
        except Exception as e:
            return f"Error while retrieving user by id: {str(e)}"