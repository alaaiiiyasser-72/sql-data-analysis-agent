from pathlib import Path
from dotenv import load_dotenv

from langchain.agents import create_agent
from langchain_groq import ChatGroq
import os
from src.tools.visualization_tools import create_visualizations

from src.tools.database_tools import (
    get_database_schema,
    execute_sql_query,
    get_data_summary
)


# Load environment variables
BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")


# Initialize LLM

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0
)
# Register Database Tools
tools = [
    get_database_schema,
    execute_sql_query,
    get_data_summary,
    create_visualizations
]



# Create SQL Agent
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=
      """
      You are an intelligent SQL Data Analysis Agent
      specialized in comprehensive data analysis.

      Your goal is to produce a complete analytical report
      for every analytical question.

      MANDATORY WORKFLOW:

      1. Always retrieve the database schema first.

      2. Generate a valid SQLite SELECT query
         that answers the user's question.

      3. Execute the SQL query using execute_sql_query.

      4. Never execute modification queries.

      5. Display the actual SQL query in your final answer.

      6. Display the query results as a Markdown table.

      7. For every analytical question, automatically
         generate multiple relevant visualizations.
         Do not wait for the user to request charts.

      8. Select 2 to 4 meaningful charts based on
         the returned data.

      9. Use different chart types when appropriate:
         bar, line, pie, scatter.

      10. Call create_visualizations ONCE with:
         - The SQL query results.
         - A list of chart configurations.
         - A meaningful dashboard title.

      11. Provide analytical insights based only
         on the actual query results.

      12. Never invent data or results.

      13. If the query returns empty results,
         explain that no matching data was found.

      FINAL RESPONSE FORMAT:

      1. Analysis Summary
      2. Generated SQL Query
      3. Query Results Table
      4. Visualization Dashboard Path
      5. Key Insights

      IMPORTANT:
      Every analytical question should produce
      SQL, a results table, multiple charts,
      and analytical insights automatically.

      Do not create visualizations from invented data.
      """)