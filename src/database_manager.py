import sqlite3
import pandas as pd

from pathlib import Path
from src.utils.sql_validator import SQLValidator


BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE_PATH = BASE_DIR / "database" / "superstore.db"


class DatabaseManager:

    def __init__(self, database_path=DATABASE_PATH):

        self.database_path = Path(database_path).resolve()

        if not self.database_path.exists():
            raise FileNotFoundError(
                f"Database not found: {self.database_path}"
            )

    def get_connection(self):

        database_uri = self.database_path.as_uri() + "?mode=ro"

        conn = sqlite3.connect(
            database_uri,
            uri=True
        )

        conn.execute("PRAGMA query_only = ON")

        return conn

    def execute_read_query(self, query):
        SQLValidator.validate(query)

        conn = self.get_connection()

        try:
            cursor = conn.cursor()
            cursor.execute(query)

            rows = cursor.fetchall()
            columns = [column[0] for column in cursor.description]

            results = [
                dict(zip(columns, row))
                for row in rows
            ]

            return results

        finally:
            conn.close()


    def execute_query(self, query):

        return self.execute_read_query(query)

    def get_schema(self):

        conn = self.get_connection()

        try:
            cursor = conn.cursor()

            cursor.execute("PRAGMA table_info(superstore)")

            columns = cursor.fetchall()

            schema = []

            for column in columns:

                schema.append({
                    "column_name": column[1],
                    "data_type": column[2]
                })

            return schema

        finally:
            conn.close()

    def get_data_summary(self):

        conn = self.get_connection()

        try:
            df = pd.read_sql_query(
                "SELECT * FROM superstore",
                conn
            )

            summary = {
                "total_rows": len(df),

                "total_columns": len(df.columns),

                "missing_values": df.isnull().sum().to_dict(),

                "duplicate_rows": int(df.duplicated().sum()),

                "numerical_statistics": df.describe(
                    include="number"
                ).to_dict(),

                "categorical_statistics": df.describe(
                    include=["object"]
                ).to_dict()
            }

            return summary

        finally:
            conn.close()