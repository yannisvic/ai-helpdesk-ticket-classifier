from pathlib import Path
import sys

import pandas as pd
import streamlit as st
import altair as alt


# Add the project src folder to Python path so Streamlit can import project modules.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(PROJECT_ROOT / "src"))

from predict import predict_ticket


# Configure the Streamlit page.
st.set_page_config(
    page_title="AI Helpdesk Ticket Classifier",
    page_icon="🎫",
    layout="wide",
)


# Custom CSS for a cleaner portfolio-style UI.
st.markdown(
    """
    <style>
    .main-title {
        font-size: 34px;
        font-weight: 700;
        margin-bottom: 4px;
        color: #111827;
    }

    .subtitle {
        font-size: 15px;
        color: #6b7280;
        margin-bottom: 24px;
    }

    .status-badge {
        display: inline-block;
        background-color: #eef2ff;
        color: #3730a3;
        padding: 5px 10px;
        border-radius: 999px;
        font-size: 12px;
        font-weight: 600;
        margin-bottom: 18px;
    }

    .result-card {
        background-color: #ffffff;
        padding: 16px;
        border-radius: 12px;
        border: 1px solid #e5e7eb;
        box-shadow: 0px 1px 3px rgba(0,0,0,0.05);
        margin-bottom: 12px;
    }

    .section-title {
        font-size: 20px;
        font-weight: 700;
        margin-top: 18px;
        margin-bottom: 8px;
        color: #111827;
    }

    .sidebar-small {
        font-size: 12px;
        color: #4b5563;
        line-height: 1.45;
    }

    .footer-note {
        font-size: 12px;
        color: #6b7280;
        margin-top: 30px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# Create a small colored badge for ticket priority.
def priority_badge(priority: str) -> str:
    """Return a small HTML badge based on the predicted priority."""
    colors = {
        "Low": "#16a34a",
        "Medium": "#ca8a04",
        "High": "#ea580c",
        "Critical": "#dc2626",
    }
    color = colors.get(priority, "#6b7280")

    return (
        f"<span style='background-color:{color}; color:white; "
        f"padding:6px 12px; border-radius:999px; font-size:13px; "
        f"font-weight:600;'>{priority}</span>"
    )


# Convert a value_counts Series into a clean two-column DataFrame.
def build_summary_table(series: pd.Series, label_column: str) -> pd.DataFrame:
    """Convert value counts into a readable summary table."""
    return (
        series.reset_index()
        .rename(columns={"index": label_column, series.name: "Count"})
    )


# Sidebar project information.
with st.sidebar:
    st.markdown("### System Overview")
    st.markdown(
        """
        <div class="sidebar-small">
        AI-powered IT helpdesk ticket triage system.<br><br>
        <b>Models</b><br>
        Category Classifier<br>
        Priority Classifier<br><br>
        <b>Tech Stack</b><br>
        Python<br>
        scikit-learn<br>
        Streamlit<br>
        pandas<br><br>
        <b>Status</b><br>
        Portfolio Prototype
        </div>
        """,
        unsafe_allow_html=True,
    )


# Main page header.
st.markdown(
    "<div class='main-title'>AI Helpdesk Ticket Classifier</div>",
    unsafe_allow_html=True,
)
st.markdown(
    "<div class='subtitle'>Machine learning assistant for IT ticket triage, priority prediction and support team routing.</div>",
    unsafe_allow_html=True,
)
st.markdown(
    "<span class='status-badge'>Portfolio Prototype · Synthetic Data · ML-powered Triage</span>",
    unsafe_allow_html=True,
)


tab_single, tab_bulk = st.tabs(["Single Ticket Analysis", "Bulk CSV Analysis"])


with tab_single:
    st.markdown("### Single Ticket Analysis")
    st.caption("Analyze one IT support ticket and receive category, priority, routing and response recommendations.")

    # Example inputs help users test the app quickly.
    example_ticket = st.selectbox(
        "Try an example ticket",
        [
            "",
            "My VPN disconnects every few minutes when working remotely.",
            "I received a suspicious email asking for my password.",
            "The printer is offline and users cannot print documents.",
            "Outlook crashes every time I open my mailbox.",
            "I need a password reset for my account.",
        ],
    )

    ticket_text = st.text_area(
        "Helpdesk ticket",
        value=example_ticket,
        placeholder="Example: My VPN disconnects every few minutes.",
        height=150,
    )

    if st.button("Analyze Ticket", type="primary"):
        if not ticket_text.strip():
            st.warning("Please enter a helpdesk ticket before analyzing.")
        else:
            try:
                result = predict_ticket(ticket_text)

                st.markdown("### Prediction Result")

                col1, col2 = st.columns(2)

                with col1:
                    st.metric("Predicted Category", result["predicted_category"])
                    st.write("Category Confidence")
                    st.progress(result["category_confidence"])
                    st.caption(f"{result['category_confidence'] * 100:.0f}% confidence")

                with col2:
                    st.markdown("Predicted Priority")
                    st.markdown(
                        priority_badge(result["predicted_priority"]),
                        unsafe_allow_html=True,
                    )
                    st.write("Priority Confidence")
                    st.progress(result["priority_confidence"])
                    st.caption(f"{result['priority_confidence'] * 100:.0f}% confidence")

                st.markdown("### Routing Recommendation")
                st.info(result["department"])

                st.markdown("### Model Explanation")
                st.markdown(
                    f"<div class='result-card'>{result['explanation']}</div>",
                    unsafe_allow_html=True,
                )

                st.markdown("### Suggested First Response")
                st.success(result["suggested_response"])

            except Exception as error:
                st.error(f"An error occurred: {error}")


with tab_bulk:
    st.markdown("### Bulk CSV Analysis")
    st.caption("Upload a CSV file containing a ticket_text column to classify multiple tickets at once.")

    uploaded_file = st.file_uploader(
        "Upload a CSV file with a ticket_text column",
        type=["csv"],
    )

    if uploaded_file is not None:
        try:
            input_df = pd.read_csv(uploaded_file)

            st.markdown("### Uploaded Data Preview")
            st.dataframe(input_df.head(), width="stretch")

            if "ticket_text" not in input_df.columns:
                st.error("The uploaded CSV must contain a column named 'ticket_text'.")
            else:
                if st.button("Analyze CSV Tickets", type="primary"):
                    results = []

                    # Classify every ticket in the uploaded CSV file.
                    for ticket_text in input_df["ticket_text"]:
                        prediction = predict_ticket(str(ticket_text))

                        results.append(
                            {
                                "ticket_text": prediction["ticket_text"],
                                "predicted_category": prediction["predicted_category"],
                                "category_confidence": prediction["category_confidence"],
                                "predicted_priority": prediction["predicted_priority"],
                                "priority_confidence": prediction["priority_confidence"],
                                "department": prediction["department"],
                            }
                        )

                    results_df = pd.DataFrame(results)

                    st.markdown("### Bulk Prediction Results")
                    st.dataframe(results_df, width="stretch")

                    st.markdown("### Executive Summary")
                    st.caption("High-level operational overview based on the uploaded ticket batch.")

                    total_tickets = len(results_df)
                    critical_tickets = len(results_df[results_df["predicted_priority"] == "Critical"])
                    high_tickets = len(results_df[results_df["predicted_priority"] == "High"])
                    top_category = results_df["predicted_category"].value_counts().idxmax()
                    busiest_department = results_df["department"].value_counts().idxmax()

                    col1, col2, col3, col4 = st.columns(4)
                    col1.metric("Total Tickets", total_tickets)
                    col2.metric("Critical Tickets", critical_tickets)
                    col3.metric("High Priority Tickets", high_tickets)
                    col4.metric("Top Category", top_category)

                    st.info(f"Busiest support team in this upload: {busiest_department}")

                    st.markdown("### Operational Analytics Dashboard")

                    category_counts = results_df["predicted_category"].value_counts()
                    priority_counts = results_df["predicted_priority"].value_counts()
                    department_counts = results_df["department"].value_counts()

                    category_table = build_summary_table(category_counts, "Category")
                    priority_table = build_summary_table(priority_counts, "Priority")
                    department_table = build_summary_table(department_counts, "Department")

                    table_col1, table_col2 = st.columns(2)

                    with table_col1:
                        st.markdown("#### Category Summary")
                        st.dataframe(category_table, width="stretch", hide_index=True)

                    with table_col2:
                        st.markdown("#### Priority Summary")
                        st.dataframe(priority_table, width="stretch", hide_index=True)

                    st.markdown("#### Department Workload")
                    st.dataframe(department_table, width="stretch", hide_index=True)

                    # A single minimal bar chart is enough for visual context without cluttering the dashboard.
                    import altair as alt

                    # Prepare chart data
                    department_chart_data = (
                        results_df["department"]
                        .value_counts()
                        .reset_index()
                    )

                    department_chart_data.columns = ["department", "count"]

                    # Split long labels into multiple lines
                    department_chart_data["department_label"] = (
                        department_chart_data["department"]
                        .str.replace(" ", "\n", regex=False)
                    )

                    department_chart = (
                        alt.Chart(department_chart_data)
                        .mark_bar(cornerRadiusTopLeft=6, cornerRadiusTopRight=6)
                        .encode(
                            x=alt.X(
                                "department_label:N",
                                title=None,
                                axis=alt.Axis(
                                    labelAngle=0,
                                    labelFontSize=11,
                                    labelLimit=120,
                                ),
                                sort="-y",
                            ),
                            y=alt.Y(
                                "count:Q",
                                title="Tickets",
                                axis=alt.Axis(
                                    grid=False,
                                ),
                            ),
                            tooltip=[
                                alt.Tooltip("department:N", title="Department"),
                                alt.Tooltip("count:Q", title="Tickets"),
                            ],
                        )
                        .properties(
                            height=320
                        )
                    )

                    st.markdown("#### Department Workload Chart")
                    st.altair_chart(
                        department_chart,
                        width="stretch",
                    )

                    csv_output = results_df.to_csv(index=False).encode("utf-8")

                    st.download_button(
                        label="Download Results as CSV",
                        data=csv_output,
                        file_name="classified_helpdesk_tickets.csv",
                        mime="text/csv",
                    )

        except Exception as error:
            st.error(f"An error occurred while processing the file: {error}")


st.markdown(
    "<div class='footer-note'>This is a portfolio prototype using synthetic data. It should not be presented as an enterprise-ready production system.</div>",
    unsafe_allow_html=True,
)
