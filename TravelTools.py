# TravelTools.py
from crewai.tools import tool
from langchain_community.tools import DuckDuckGoSearchResults

class SearchTool:
    @tool("Web Search")
    def search_web(query: str) -> str:
        """Search the web and return clean results"""
        search = DuckDuckGoSearchResults(num_results=6)
        return search.run(query)