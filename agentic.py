import asyncio
import os

from dotenv import load_dotenv
from pydantic_ai import Agent

from knowledge_path import search_files, get_knowledge_files


# Load environment variables from .env
load_dotenv()


# Check that the OpenAI API key exists
if os.getenv("OPENAI_API_KEY") is None:
    raise ValueError(
        "OPENAI_API_KEY environment variable is not set. "
        "Please set it in your .env file."
    )


# Define the AI agent
agent = Agent(
    "openai-chat:gpt-5-nano",

    tools=[
        search_files
    ],

    instructions="""
    You are an agent that can search the knowledge files.

    You have two tools:

    1. search_files:
       Use this function to search for specific patterns
       inside the knowledge files.

    2. get_knowledge_files:
       Use this function to retrieve the list of
       available knowledge files.

    Use these tools to answer questions based on
    the knowledge files.

    If the requested information cannot be found,
    return:
    'Pattern not found in the knowledge files.'
    """
)


# Main program
async def main():

    question = "how much is the my rent and when should i pay every month "

    result = await agent.run(question)

    print(f"Agent result: {result.output}")
    print(f" Api usage: {result.usage}")


# Run the program
if __name__ == "__main__":
    asyncio.run(main())