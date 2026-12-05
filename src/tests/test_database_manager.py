from src.database_manager import DatabaseManager


db = DatabaseManager()


# Test SQL Query
query = """
SELECT Region, SUM(Sales)
FROM superstore
GROUP BY Region
ORDER BY SUM(Sales) DESC;
"""

results = db.execute_query(query)

print("Query Results:")

for row in results:
    print(row)


# Test Database Schema
print("\nDatabase Schema:")

schema = db.get_schema()

for column in schema:
    print(column)


# Test Invalid Query

print("\nTesting Invalid Query:")

try:

    db.execute_read_query(
        "DROP TABLE superstore"
    )

except ValueError as e:

    print("Validation Error:", e)

print("\nTesting Invalid Query:")

try:
    db.execute_read_query("DROP TABLE superstore")

except ValueError as e:
    print("Validation Error:", e)

db = DatabaseManager()

summary = db.get_data_summary()

print("\nData Summary:")

for key, value in summary.items():

    print(f"\n{key}:")
    print(value)