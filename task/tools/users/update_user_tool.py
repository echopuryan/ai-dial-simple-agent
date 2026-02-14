from typing import Any

from task.tools.users.base import BaseUserServiceTool
from task.tools.users.models.user_info import UserUpdate


class UpdateUserTool(BaseUserServiceTool):

    @property
    def name(self) -> str:
        return "update_user"

    @property
    def description(self) -> str:
        return "Tool for updating an existing user's information. It takes the user ID and new user information as input and returns the updated user's details."

    @property
    def input_schema(self) -> dict[str, Any]:
        return {
            "type": "object",
            "properties": {
                "id": {
                    "type": "integer",
                    "description": "The unique identifier of the user to be updated"
                },
                "new_info": UserUpdate.model_json_schema()
            },
            "required": ["id", "new_info"]
        }

    def execute(self, arguments: dict[str, Any]) -> str:
        id = arguments.get("id")
        new_info_data = arguments.get("new_info")
        if id is None or new_info_data is None:
            return "Error: Both 'id' and 'new_info' are required in the arguments."
        try:
            new_info = UserUpdate.model_validate(new_info_data)
            updated_user = self._user_client.update_user(id, new_info)
            return f"User updated successfully with ID: {updated_user.id}, Name: {updated_user.name}, Email: {updated_user.email}"
        except Exception as e:
            return f"Error while updating the user: {str(e)}"
        