class SQLValidator:

    ALLOWED_COMMANDS = ("SELECT", "WITH")

    @staticmethod
    def validate(query):

        if not query or not query.strip():
            raise ValueError("SQL query cannot be empty.")

        normalized_query = query.strip().upper()

        if not normalized_query.startswith(
            SQLValidator.ALLOWED_COMMANDS
        ):
            raise ValueError(
                "Only SELECT queries are allowed."
            )

        if ";" in query.rstrip().rstrip(";"):
            raise ValueError(
                "Multiple SQL statements are not allowed."
            )

        return True