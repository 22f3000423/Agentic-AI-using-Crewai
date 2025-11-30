# agents.py

from crewai import Agent, Task, Crew
from dotenv import load_dotenv
import os

load_dotenv()

# Define Agent
query_agent = Agent(
    role="Research AI Agent",
    goal="Fetch and summarize information for user query",
    backstory="An intelligent assistant capable of researching & summarizing.",
    allow_delegation=False
)

# Function to process request
def run_query(question):
    task = Task(
        description=f"Answer the following query clearly and concisely:\n{question}",
        agent=query_agent,
        expected_output="Short structured answer in bullet points."
    )

    crew = Crew(agents=[query_agent], tasks=[task])
    result = crew.run()
    return result