from agents import Agent
from ageny_config import model
from tool import web_searcher

myAgent = Agent(
    name="MyAgent",
    instructions="You are a helpful assistant.",
    model=model,
    tools=[web_searcher]
)
