from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.duckduckgo import DuckDuckGoTools
import os
from dotenv import load_dotenv
load_dotenv()

os.environ["OPENAI_API_KEY"]=os.getenv("OPENAI_API_KEY")


agent=Agent(
    model=OpenAIChat(id="gpt-4o"),
    description="You are an assistant please reply based on the user queries and always reply in 2 lines.",
    tools=[DuckDuckGoTools()],
    markdown=True
)
# agent=Agent(
#     model=OpenAIChat(id="gpt-4o"),
#     description="You are an assistant please reply based on the user queries and always reply in 2 lines with a follow up question.",
#     markdown=True
# )

agent.print_response("What is the normal weather condition in vastang kunj, new delhi, india",stream=True)