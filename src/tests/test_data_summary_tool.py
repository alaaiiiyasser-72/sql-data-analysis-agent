from src.tools.database_tools import get_data_summary

result = get_data_summary.invoke({})

print("Data Summary Tool Output:")
print(result)