from pydantic_ai import capture_run_messages

from agent import agent
from tools import tool_calls

if __name__ == "__main__":
    # Run the agent in a loop to allow multiple queries.
    while True:
        query = input("Ask me about cat breeds (or type 'exit' to quit): ")
        if query.lower() == "exit":
            break
        with capture_run_messages() as messages:
            try:
                result = agent.run_sync(query)
                print(result.output)
                calls = tool_calls(result)
                if calls:
                    print("Tool calls made during this run:")
                    for tool_name, args in calls:
                        print(f"  Tool: {tool_name}, Args: {args}")
            except Exception as err:
                print(err)
