from typing import Any

from task.tools.users.base import BaseUserServiceTool
from task.tools.users.models.user_info import UserCreate


class CreateUserTool(BaseUserServiceTool):

    @property
    def name(self) -> str:
        return "add_user"

    @property
    def description(self) -> str:
        return "Tool for creating a new user. It takes user information as input and returns the created user's details, including the assigned user ID."

    @property
    def input_schema(self) -> dict[str, Any]:
        return UserCreate.model_json_schema()

    def execute(self, arguments: dict[str, Any]) -> str:
        UserCreate.model_validate(arguments)
        user_create = UserCreate.model_validate(arguments)
        try:
            created_user = self._user_client.add_user(user_create)
            return f"User created successfully with ID: {created_user.id}, Name: {created_user.name}, Email: {created_user.email}"
        except Exception as e:
            return f"Error while creating a new user: {str(e)}"
