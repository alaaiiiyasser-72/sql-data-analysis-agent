from langchain.tools import tool

from src.database_manager import DatabaseManager


db = DatabaseManager()


@tool
def get_database_schema() -> list:
    """
    Retrieve the database schema, including table columns
    and their data types.

    Use this tool to understand the database structure
    before generating SQL queries.
    """

    return db.get_schema()


@tool
def execute_sql_query(query: str) -> list:
    """
    Execute a read-only SQL query on the database
    and return the query results.

    Use this tool to retrieve and analyze data
    from the superstore database.
    """

    results = db.execute_read_query(query)

    return results

@tool
def get_data_summary() -> dict:
    """
    Retrieve a statistical summary of the Superstore dataset.

    Returns total rows, total columns, missing values,
    duplicate rows, numerical statistics,
    and categorical statistics.

    Use this tool to understand the dataset
    before performing data analysis.
    """

    return db.get_data_summary()