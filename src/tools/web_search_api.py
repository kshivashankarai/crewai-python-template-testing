from crewai.tools import BaseTool
from pydantic import BaseModel


class WebSearchApiArgs(BaseModel):
    query: str


class WebSearchApi(BaseTool):
    args_schema = WebSearchApiArgs

    def _run(self, query: str):
        # Stub implementation
        return f"Stubbed search results for query: {query}"
