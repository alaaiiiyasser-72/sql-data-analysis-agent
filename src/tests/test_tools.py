from src.tools.database_tools import (
    get_database_schema,
    execute_sql_query
)


# Test Schema Tool
print("Testing Schema Tool:")

schema = get_database_schema.invoke({})

print(schema)


# Test SQL Tool
print("\nTesting SQL Tool:")

result = execute_sql_query.invoke({
    "query": """
    SELECT Region, SUM(Sales) AS Total_Sales
    FROM superstore
    GROUP BY Region
    ORDER BY Total_Sales DESC;
    """
})

print(result)