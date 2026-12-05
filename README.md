# SQL Data Analysis Agent

An AI-powered data analysis application that allows users to explore a
dataset using natural-language questions. The agent translates
analytical questions into SQL queries, executes read-only queries
against a SQLite database, presents the results, generates interactive
visualizations, and summarizes key insights.

The current project is configured around the **Superstore** dataset. The
cleaning and analysis workflow is implemented for this dataset; support
for uploading and automatically configuring arbitrary company datasets
is a potential future enhancement.

## Table of Contents

-   [Overview](#overview)
-   [Key Features](#key-features)
-   [How It Works](#how-it-works)
-   [Architecture](#architecture)
-   [Technology Stack](#technology-stack)
-   [Project Structure](#project-structure)
-   [Getting Started](#getting-started)
-   [Environment Configuration](#environment-configuration)
-   [Running the Application](#running-the-application)
-   [Example Questions](#example-questions)
-   [Outputs](#outputs)
-   [Security and Query Safety](#security-and-query-safety)
-   [Current Scope and Limitations](#current-scope-and-limitations)
-   [Future Improvements](#future-improvements)

## Overview

SQL Data Analysis Agent makes database analysis more accessible to users
who may not know SQL.

A user enters a question in natural language through a Streamlit
interface. The LangChain agent uses its tools to inspect the database
schema and dataset summary, generate and execute an SQL query, and
create charts from the returned data. The final response includes an
analysis summary, the generated SQL query, a results table, a dashboard
location, and key insights.

## Key Features

-   **Natural-language data analysis:** Ask analytical questions without
    writing SQL manually.
-   **Database schema inspection:** Retrieve the columns and data types
    of the Superstore table.
-   **Dataset profiling:** Review row and column counts, missing values,
    duplicate rows, and descriptive statistics.
-   **AI-powered SQL generation:** Use a Groq-hosted language model
    through LangChain tool calling to generate SQL for analytical
    questions.
-   **Read-only query execution:** Execute validated queries against
    SQLite in read-only mode.
-   **SQL result presentation:** Return query results as structured
    records that can be displayed in a table.
-   **Interactive visualizations:** Generate Plotly bar, line, pie, and
    scatter charts.
-   **HTML dashboard generation:** Combine multiple charts into a single
    interactive HTML dashboard.
-   **Streamlit interface:** Submit questions, read the analysis report,
    inspect tool calls, and view the generated dashboard.

## How It Works

1.  **Data preparation:** The current cleaning script loads the raw
    Superstore CSV, removes duplicate rows, and saves a cleaned CSV
    file.
2.  **Database storage:** The cleaned dataset is represented in the
    project's SQLite database (`database/superstore.db`).
3.  **User question:** The user enters an analytical question in the
    Streamlit application.
4.  **Schema inspection:** The agent retrieves the database schema
    before constructing a query.
5.  **SQL generation:** The language model generates a SQLite `SELECT`
    query relevant to the question.
6.  **Validation and execution:** The query is passed to the SQL
    validation layer and executed through the read-only database
    connection.
7.  **Results and insights:** The agent uses the returned data to
    prepare a summary, SQL query, results table, and key insights.
8.  **Visualization:** The agent selects relevant chart configurations
    and calls the visualization tool to create an HTML dashboard.
9.  **Dashboard display:** Streamlit loads the newly generated dashboard
    and embeds it in the application.

## Architecture

``` mermaid
flowchart TD
    A[Raw Superstore CSV] --> B[Data Cleaning]
    B --> C[Cleaned CSV]
    C --> D[SQLite Database]
    U[User natural-language question] --> S[Streamlit UI]
    S --> AG[LangChain AI Agent]
    D <--> T[Database Tools]
    AG --> T
    T --> SC[Get Database Schema]
    T --> SUM[Get Data Summary]
    T --> V[SQL Validator]
    V --> Q[Read-only SQL Execution]
    Q --> R[Query Results]
    R --> AG
    AG --> INS[Analysis Summary and Insights]
    AG --> CH[Visualization Tool]
    R --> CH
    CH --> HTML[Interactive Plotly HTML Dashboard]
    INS --> S
    HTML --> S
```

### Agent Tools

  -----------------------------------------------------------------------
  Tool                                Responsibility
  ----------------------------------- -----------------------------------
  `get_database_schema`               Retrieves the column names and data
                                      types from the `superstore` table.

  `get_data_summary`                  Returns dataset dimensions,
                                      missing-value counts, duplicate-row
                                      count, and numerical/categorical
                                      descriptive statistics.

  `execute_sql_query`                 Validates and executes a read-only
                                      SQL query, returning rows as a list
                                      of dictionaries.

  `create_visualizations`             Creates multiple Plotly charts from
                                      query results and saves them
                                      together in an HTML dashboard.
  -----------------------------------------------------------------------

## Technology Stack

  Area                      Technology
  ------------------------- -----------------------
  Programming language      Python
  Data processing           Pandas
  AI agent framework        LangChain
  Language model provider   Groq
  Language model            `openai/gpt-oss-120b`
  Database                  SQLite
  Query language            SQL
  Data visualization        Plotly Express
  Web application           Streamlit
  Environment variables     python-dotenv

## Project Structure

``` text
.
├── app.py
├── data/
│   ├── raw/
│   │   └── superstore.csv
│   ├── cleaned_superstore.csv
│   └── cleaned_superstore.py
├── database/
│   └── superstore.db
├── requirements.txt
├── src/
│   ├── agent/
│   │   ├── __init__.py
│   │   └── graph.py
│   ├── clean_data.py
│   ├── database.py
│   ├── database_manager.py
│   ├── explore_data.py
│   ├── tests/
│   │   ├── test_agent.py
│   │   ├── test_data_summary_tool.py
│   │   ├── test_database_manager.py
│   │   ├── test_queries.py
│   │   ├── test_sql_validator.py
│   │   └── test_tools.py
│   ├── tools/
│   │   ├── __init__.py
│   │   ├── database_tools.py
│   │   ├── tool_calling.py
│   │   └── visualization_tools.py
│   └── utils/
│       └── sql_validator.py
└── outputs/
    └── visualizations/
```

Generated dashboard files are saved under `outputs/visualizations/`. The
directory is created by the visualization tool when it runs.

## Getting Started

### 1. Clone the repository

``` bash
git clone <YOUR_REPOSITORY_URL>
cd sql-data-analysis-agent
```

Replace `<YOUR_REPOSITORY_URL>` with the URL of your GitHub repository.

### 2. Create and activate a virtual environment

``` bash
python -m venv .venv
```

On Windows:

``` powershell
.venv\Scripts\activate
```

On Linux or WSL:

``` bash
source .venv/bin/activate
```

### 3. Install dependencies

``` bash
pip install -r requirements.txt
```

### 4. Configure the environment variable

Create a `.env` file in the project root and add your Groq API key:

``` env
GROQ_API_KEY=your_groq_api_key
```

Do not commit `.env` or expose your API key. Make sure `.env` is
included in `.gitignore`.

### 5. Check the database

The application expects the SQLite database at:

``` text
database/superstore.db
```

The database must contain a table named `superstore`. A copy of the
database is included in the project structure. If you replace or rebuild
the dataset, make sure the database schema and table name match what the
database tools expect.

## Running the Application

From the project root, run:

``` bash
streamlit run app.py
```

Open the local URL printed by Streamlit in your browser.

Enter an analytical question in the text area and select **Analyze
Data**. The application displays the agent's report and, when a new
dashboard is generated, embeds the interactive charts in the page.

## Example Questions

Try questions such as:

-   What are the total sales and profit for each region?
-   Which product categories generate the highest sales?
-   Compare sales and profit across customer segments.
-   Which regions have the highest average profit?
-   Show the sales distribution across regions.
-   Analyze the relationship between sales and profit.

The exact questions you can ask depend on the columns available in the
database.

## Outputs

For an analytical question, the agent is instructed to provide:

1.  **Analysis Summary** --- a short description of the analysis.
2.  **Generated SQL Query** --- the SQL statement used to answer the
    question.
3.  **Query Results Table** --- the returned records in tabular form.
4.  **Visualization Dashboard Path** --- the location of the generated
    dashboard.
5.  **Key Insights** --- observations based on the query results.

The visualization tool supports these chart types:

-   Bar chart
-   Line chart
-   Pie chart
-   Scatter plot

Each generated dashboard is saved as a uniquely named HTML file in
`outputs/visualizations/`. Plotly charts are interactive.

## Security and Query Safety

The database manager applies multiple read-only safeguards:

-   SQL statements are passed through the project's `SQLValidator`
    before execution.
-   SQLite is opened using a read-only database URI (`mode=ro`).
-   The connection enables `PRAGMA query_only = ON`.
-   Query results are fetched and returned without exposing a write
    operation through the analysis tool.

These safeguards are intended to prevent analytical requests from
modifying the database. They do not replace the need to review and
maintain the SQL validator as the project evolves.

## Current Scope and Limitations

-   The repository is currently configured for the Superstore dataset
    and a table named `superstore`.
-   The current cleaning code removes duplicate rows. It reports missing
    values but does not yet impute or remove them.
-   The shown cleaning code does not implement outlier treatment or
    comprehensive data-type normalization.
-   The Streamlit interface currently accepts analytical questions; a
    general-purpose CSV/Excel upload workflow is not implemented in the
    provided application code.
-   Visualization charts are generated from the query results supplied
    to the visualization tool. The agent is instructed to select
    relevant chart configurations.

## Future Improvements

-   Add CSV and Excel upload support for different datasets.
-   Build a configurable data-cleaning pipeline for missing values, data
    types, and outliers.
-   Automate database creation and table/schema configuration for
    uploaded datasets.
-   Add richer data profiling and validation before analysis.
-   Improve chart selection based on the question and the structure of
    query results.
-   Add dashboard download and export options.
-   Expand automated tests for cleaning, SQL validation, agent behavior,
    and visualization generation.

## Contributing

Contributions and suggestions are welcome. If you would like to improve
the project, consider opening an issue to discuss the change before
submitting a pull request.

## License

Add a license file and specify the project license here before
distributing the repository.
