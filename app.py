import streamlit as st

from pathlib import Path
from src.agent.graph import agent


# ==============================
# Configuration
# ==============================

BASE_DIR = Path(__file__).resolve().parent

DASHBOARD_DIR = BASE_DIR / "outputs" / "visualizations"


st.set_page_config(
    page_title="SQL Data Analysis Agent",
    page_icon="📊",
    layout="wide"
)


# ==============================
# Header
# ==============================

st.title("📊 SQL Data Analysis Agent")

st.markdown(
    """
    ### Intelligent Data Analysis Using Natural Language

    Ask questions about your data and let AI generate
    SQL queries, analyze results, and create visualizations.
    """
)

st.divider()


# ==============================
# User Input
# ==============================

question = st.text_area(
    "Ask your analytical question:",
    placeholder="Example: Analyze sales and profit performance across regions.",
    height=100
)

analyze_button = st.button(
    "Analyze Data 🚀",
    type="primary",
    use_container_width=True
)


# ==============================
# Agent Execution
# ==============================

if analyze_button:

    if not question.strip():

        st.warning("Please enter a question first.")

    else:

        # Track existing dashboards
        previous_dashboards = set(
            DASHBOARD_DIR.glob("dashboard_*.html")
        )

        try:

            with st.spinner(
                "AI Agent is analyzing your data..."
            ):

                response = agent.invoke({
                    "messages": [
                        {
                            "role": "user",
                            "content": question
                        }
                    ]
                })

            # Get final agent response
            final_response = response["messages"][-1].content

            st.success("Analysis completed successfully!")

            # ==============================
            # Analysis Report
            # ==============================

            st.subheader("📋 Analysis Report")

            st.markdown(final_response)

            # ==============================
            # SQL Query & Tool Calls
            # ==============================

            with st.expander("🔍 Agent Execution Trace"):

                for message in response["messages"]:

                    if hasattr(message, "tool_calls"):

                        for call in message.tool_calls:

                            st.write(
                                f"**Tool:** {call['name']}"
                            )

                            st.json(call["args"])

            # ==============================
            # Dashboard
            # ==============================

            st.divider()

            st.subheader("📊 Interactive Dashboard")

            current_dashboards = set(
                DASHBOARD_DIR.glob("dashboard_*.html")
            )

            new_dashboards = (
                current_dashboards - previous_dashboards
            )

            if new_dashboards:

                latest_dashboard = max(
                    new_dashboards,
                    key=lambda file: file.stat().st_mtime
                )

                html_content = latest_dashboard.read_text(
                    encoding="utf-8"
                )

                st.components.v1.html(
                    html_content,
                    height=1600,
                    scrolling=True
                )

            else:

                st.info(
                    "No new dashboard was generated for this question."
                )

        except Exception as e:

            st.error(f"An error occurred: {str(e)}")                      
