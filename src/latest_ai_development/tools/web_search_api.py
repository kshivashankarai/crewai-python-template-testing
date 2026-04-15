from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field


class WebSearchApiInput(BaseModel):
    """Input schema for WebSearchApi."""
    query: str = Field(..., description="Search query to be used by the WebSearchApi tool.")


class WebSearchApi(BaseTool):
    name: str = "web_search_api"
    description: str = (
        "Tool to perform web search queries for a given query string."
    )
    args_schema: Type[BaseModel] = WebSearchApiInput

    def _run(self, query: str) -> str:
        # Implementation goes here
        return ""  # Return search results as a string
