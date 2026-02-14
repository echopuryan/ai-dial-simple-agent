from typing import Any

from task.tools.users.base import BaseUserServiceTool


class DeleteUserTool(BaseUserServiceTool):

    @property
    def name(self) -> str:
        return "delete_user"

    @property
    def description(self) -> str:
        return "Tool for deleting a user by ID. It takes a user ID as input and returns a confirmation message if the deletion was successful or an error message if the user was not found."

    @property
    def input_schema(self) -> dict[str, Any]:
        return {
            "type": "object",
            "properties": {
                "id": {
                    "type": "integer",
                    "description": "The unique identifier of the user to be deleted"
                }
            },
            "required": ["id"]
        }

    def execute(self, arguments: dict[str, Any]) -> str:
        id = arguments.get("id")
        if id is None:
            return "Error: 'id' is required to delete a user."
        try:    
            self._user_client.delete_user(id)
            return f"User with ID: {id} deleted successfully."
        except Exception as e:
            return f"Error while deleting user by id: {str(e)}"