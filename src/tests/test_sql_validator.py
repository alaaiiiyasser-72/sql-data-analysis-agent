from src.utils.sql_validator import SQLValidator


# Valid Queries
valid_queries = [
    "SELECT * FROM superstore",
    "SELECT Region, SUM(Sales) FROM superstore GROUP BY Region",
    "WITH sales AS (SELECT * FROM superstore) SELECT * FROM sales"
]


# Invalid Queries
invalid_queries = [
    "",
    "DROP TABLE superstore",
    "DELETE FROM superstore",
    "UPDATE superstore SET Sales = 0",
    "SELECT * FROM superstore; DROP TABLE superstore;"
]


print("Testing Valid Queries:\n")

for query in valid_queries:

    try:
        SQLValidator.validate(query)
        print(f"Accepted: {query}")

    except ValueError as e:
        print(f"Rejected: {e}")


print("\nTesting Invalid Queries:\n")

for query in invalid_queries:

    try:
        SQLValidator.validate(query)
        print(f"Accepted: {query}")

    except ValueError as e:
        print(f"Rejected: {e}")