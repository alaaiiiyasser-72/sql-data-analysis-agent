from src.agent.graph import agent


response = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": "What are the total number of rows and columns in the dataset?"
        }
    ]
})


print("\nAgent Response:\n")

print(response["messages"][-1].content)