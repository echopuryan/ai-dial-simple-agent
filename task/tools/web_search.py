from typing import Any

import requests

from task.tools.base import BaseTool


class WebSearchTool(BaseTool):

    def __init__(self, api_key: str, endpoint: str):
        self.__api_key = api_key
        self.__endpoint = f"{endpoint}/openai/deployments/gemini-2.5-pro/chat/completions"

    @property
    def name(self) -> str:
        return "web_search_tool"
        #TODO: Provide tool name as `web_search_tool`
        # raise NotImplementedError()

    @property
    def description(self) -> str:
        return "Tool for doing web search using Google Search. It takes a search query as input and returns relevant information from the web."
        #TODO: Provide description of this tool
        # raise NotImplementedError()

    @property
    def input_schema(self) -> dict[str, Any]:
        return {
            "type": "object",
            "properties": {
                "request": {
                    "type": "string",
                    "description": "The search query or question to search for on the web"
                }
            },
            "required": ["request"]
        }
        #TODO: Provide tool params Schema (it applies `request` string to search by)
        # raise NotImplementedError()

    def execute(self, arguments: dict[str, Any]) -> str:
        headers = {
            "api-key": self.__api_key,
            "Content-Type": "application/json"
        }
        request_data = {
            "messages": [
                {
                    "role": "user",
                    "content": str(arguments["request"])
                }
            ],
            "tools": [
                {
                    "type": "static_function",
                    "static_function": {
                        "name": "google_search",
                        "description": "Grounding with Google Search",
                        "configuration": {}
                    }
                }
            ]
        }

        response = requests.post(
            url=self.__endpoint,
            headers=headers,
            json=request_data
        )
        if response.status_code == 200:
            response_json = response.json()
            choice = response_json["choices"][0]
            message_data = choice["message"]
            content = message_data.get("content", "")
            return content
        else:
            return f"Error: {response.status_code} {response.text}"
        #TODO:
        # 1. Create `headers` dict: "api-key": self.__api_key, "Content-Type": "application/json"
        # 2. Create `request_data` dict with:
        #    - "messages": [{"role": "user", "content": str(arguments["request"])}]
        #    - "tools": [{"type": "static_function", "static_function": {"name": "google_search", "description": "Grounding with Google Search","configuration": {}}}]
        # 3. Make POST call with `requests` lib: `url=self.__endpoint, headers=headers, json=request_dat`
        # 4. Check if response status is 200 and if yes then return message content, otherwise return `f"Error: {response.status_code} {response.text}"`
        # raise NotImplementedError()
