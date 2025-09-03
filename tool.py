from tavily import TavilyClient
from decouple import config
from agents import function_tool

tavily_api_key = config("TAVILY_API_KEY")
tavily_client = TavilyClient(api_key=tavily_api_key)

@function_tool
def web_searcher(prompt:str):
    response = tavily_client.search(prompt)
    return response
