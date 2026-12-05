import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE_PATH = BASE_DIR / "database" / "superstore.db"


def run_query(query):

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute(query)
    results = cursor.fetchall()

    for row in results:
        print(row)

    conn.close()


def get_schema():

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("PRAGMA table_info(superstore)")

    columns = cursor.fetchall()

    for column in columns:
        print(column)

    conn.close()


if __name__ == "__main__":

    print("SQL Query Results:")

    query = """
    SELECT Region, SUM(Sales) AS Total_Sales
    FROM superstore
    GROUP BY Region
    ORDER BY Total_Sales DESC;
    """

    run_query(query)

    print("\nDatabase Schema:")

    get_schema()