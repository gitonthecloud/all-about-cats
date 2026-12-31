# Leverage Agent’s Function Calling Capabilities
# In general, Language models can’t directly access external systems like databases, APIs, files, or even the terminal.
# However, some models have function calling capabilities which the agent can invoke to access external systems and data.


import os

import requests
from pydantic_ai.messages import ToolCallPart

BASE_URL = "https://api.thecatapi.com/v1"

# This decorator registers the function as a tool that the agent can call.
# The agent/LLM will choose which tools to call based on the query and the docstrings.
# Use @agent.tool when your tool needs access to the run context,
# and @agent.tool_plain when it doesn’t.

def find_breed_info(breed_name: str) -> dict:
  # The following docstring is important. It tells the agent what it does so it knows when
  # to use it.
  """Find information about a cat breed using TheCatAPI."""

  headers = {
  "x-api-key": os.environ["CAT_API_KEY"]
  }
  response = requests.get(
    f"{BASE_URL}/breeds/search",
    params={"q": breed_name},
    headers=headers,
    timeout=10)
  
  response.raise_for_status()
  if response.status_code == 200:
      data = response.json()
      if data:
          for breed in data:
              if breed["name"] == breed_name:
                  return breed
  return {"error": "Breed not found"}

  # return response.json()


def get_cat_breeds() -> list[str]:
  """Get a list of cat breeds using TheCatAPI."""

  headers = {
  "x-api-key": os.environ["CAT_API_KEY"]
  }
  response = requests.get(
    f"{BASE_URL}/breeds",
    headers=headers,
    timeout=10)

  response.raise_for_status()
  if response.status_code == 200:
      data = response.json()
      return [breed["name"] for breed in data]
  return []


def tool_calls(result):
    """ Returns a list of tools called """
    return [
        (p.tool_name, p.args)
        for m in result.new_messages()
            for p in m.parts
                if isinstance(p, ToolCallPart)
    ]