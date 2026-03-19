from typing import Type

from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class WebSearchApiInput(BaseModel):
    """Input schema for the WebSearchApi tool."""

    query: str = Field(..., description="The search query used to gather factual notes.")


class WebSearchApi(BaseTool):
    name: str = "web_search_api"
    description: str = (
        "A placeholder web search tool that returns synthesized notes based on the query. "
        "Replace this stub with a real search integration when you are ready to pull live data."
    )
    args_schema: Type[BaseModel] = WebSearchApiInput

    def _run(self, query: str) -> str:
        # Stub implementation that echoes the query and promises synthesized results.
        return (
            f"Search results for '{query}': summary of reliable sources and distilled facts."
        )
