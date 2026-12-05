import sqlite3
import pandas as pd
from pathlib import Path

# Define project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "cleaned_superstore.csv"
DATABASE_PATH = BASE_DIR / "database" / "superstore.db"


def create_database():

    # Create database directory if it doesn't exist
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)

    # Load cleaned dataset
    df = pd.read_csv(DATA_PATH)

    # Establish database connection
    conn = sqlite3.connect(DATABASE_PATH)

    # Load dataframe into SQLite
    df.to_sql(
        name="superstore",
        con=conn,
        if_exists="replace",
        index=False
    )

    print("Database created successfully!")
    print("Table: superstore")
    print("Total Records:", len(df))

    conn.close()


if __name__ == "__main__":
    create_database()