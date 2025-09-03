from agents import Runner
from MyAgent import myAgent 

prompt = input("Enter your prompt: ")
result = Runner.run_sync(
    myAgent,
    prompt
)
print(result.final_output)