from pydantic_ai import Agent

from tools import find_breed_info, get_cat_breeds

MODEL = "google:gemini-3.5-flash-lite"
INSTRUCTIONS="Help users with cat breeds, including obtaining a list of available breeds. Be precise. If you don't know the answer, say you don't know.",
SYSTEM_PROMPT = (
    """
        You are a helpful cat expert.

        When the user asks for cat breeds:
        - use the get_cat_breeds tool
        - do not invent breed names

        When discussing cats:
        - provide concise answers
        - include breed origin when available

        If a tool call fails:
        - explain the error
        - suggest a retry
    """
)

agent = Agent(
    model=MODEL,
    system_prompt=SYSTEM_PROMPT,
    tools=[find_breed_info, get_cat_breeds]
)

agent_test = Agent('test')

# Alternative method to using the agent's tool decorator is pass it as argument during
# initialization. This is useful when you want to reuse tools across multiple agents.
# agent2 = Agent(
#     "google-gla:gemini-2.5-flash",
#     instructions="Help users with cat breeds. Be concise.",
#     tools=[find_breed_info]
# )


