from src.agent.graph import agent

response = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": """
            Analyze sales and profit performance across regions.
            """
        }
    ]
})

print("\n========== FINAL AGENT RESPONSE ==========\n")

print(response["messages"][-1].content)

print("\n========== TOOL EXECUTION TRACE ==========\n")

for message in response["messages"]:
    if hasattr(message, "tool_calls") and message.tool_calls:
        for call in message.tool_calls:
            print("Tool:", call["name"])
            print("Arguments:", call["args"])
            print("-" * 50)