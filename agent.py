import os
from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.runners import InMemoryRunner
from google.adk.tools import google_search

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if GEMINI_API_KEY is not None:
    os.environ["GEMINI_API_KEY"] = GEMINI_API_KEY
else:
    print("Authentication Error: Please make sure you have added 'GEMINI_API_KEY' to your .env file.")

# Define your agent globally in this file:
root_agent = Agent(
    name="helpful_assistant",
    model="gemini-2.5-flash-lite",
    description="A simple agent that can answer general questions.",
    instruction="You are a helpful assistant. Use Google Search for current info or if unsure.",
    tools=[google_search],
)

from google.adk.memory import InMemoryMemoryService
from google.adk.artifacts import InMemoryArtifactService
from google.adk.runners import Runner

memory_service = InMemoryMemoryService()
artifact_service = InMemoryArtifactService()

runner = Runner(
    agent=root_agent,
    app_name="agents",
    memory_service=memory_service,
    artifact_service=artifact_service,
)
