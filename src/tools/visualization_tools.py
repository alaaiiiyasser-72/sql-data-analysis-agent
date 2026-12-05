from pathlib import Path
from uuid import uuid4
from html import escape

import plotly.express as px
from langchain.tools import tool


BASE_DIR = Path(__file__).resolve().parents[2]

OUTPUT_DIR = BASE_DIR / "outputs" / "visualizations"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


@tool
def create_visualizations(
    data: list[dict],
    charts: list[dict],
    dashboard_title: str
) -> str:
    """
    Create multiple interactive Plotly charts in one HTML dashboard.

    Args:
        data: SQL query results as a list of dictionaries.

        charts: List of chart configurations.
        Each configuration must contain:
            chart_type: bar, line, pie, scatter
            x: Column for x-axis or pie labels
            y: Column for y-axis or pie values
            title: Chart title

        dashboard_title: Overall dashboard title.

    Returns:
        Path to the generated HTML dashboard.
    """

    if not data:
        return "Cannot create visualizations from empty data."

    if not charts:
        return "No chart configurations provided."

    supported_types = ["bar", "line", "pie", "scatter"]

    chart_html = []

    for index, chart in enumerate(charts):

        chart_type = chart.get("chart_type")
        x = chart.get("x")
        y = chart.get("y")
        title = chart.get("title", f"Chart {index + 1}")

        if chart_type not in supported_types:
            continue

        if not x or not y:
            continue

        if x not in data[0] or y not in data[0]:
            continue

        if chart_type == "bar":
            fig = px.bar(
                data,
                x=x,
                y=y,
                title=title
            )

        elif chart_type == "line":
            fig = px.line(
                data,
                x=x,
                y=y,
                title=title,
                markers=True
            )

        elif chart_type == "pie":
            fig = px.pie(
                data,
                names=x,
                values=y,
                title=title
            )

        else:
            fig = px.scatter(
                data,
                x=x,
                y=y,
                title=title
            )

        fig.update_layout(
            template="plotly_white",
            height=450,
            title_x=0.5
        )

        chart_html.append(
            fig.to_html(
                full_html=False,
                include_plotlyjs=True if index == 0 else False
            )
        )

    if not chart_html:
        return "No valid charts could be generated. Check chart configurations."

    filename = f"dashboard_{uuid4().hex[:8]}.html"

    file_path = OUTPUT_DIR / filename

    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>{escape(dashboard_title)}</title>

        <style>
            body {{
                font-family: Arial, sans-serif;
                background-color: #f5f7fa;
                margin: 0;
                padding: 25px;
            }}

            h1 {{
                text-align: center;
                color: #263238;
                margin-bottom: 30px;
            }}

            .chart-container {{
                background: white;
                padding: 15px;
                margin: 20px auto;
                border-radius: 12px;
                max-width: 1200px;
                box-shadow: 0 2px 8px rgba(0,0,0,0.08);
            }}
        </style>
    </head>

    <body>

        <h1>{escape(dashboard_title)}</h1>

        {"".join(
            f'<div class="chart-container">{chart}</div>'
            for chart in chart_html
        )}

    </body>
    </html>
    """

    file_path.write_text(html_content, encoding="utf-8")

    return (
        f"Dashboard created successfully. "
        f"Charts generated: {len(chart_html)}. "
        f"Path: {file_path}"
    )
