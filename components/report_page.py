import streamlit as st
from datetime import datetime
from utils.pdf_generator import generate_pdf

def show_reports(df, summary):

    st.title("📄 Executive Reports")

    st.caption(
        "Generate business-ready reports from your analysis."
    )

    st.divider()

    st.markdown("### Dataset Summary")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Rows", summary["Rows"])
        st.metric("Columns", summary["Columns"])
        st.metric("Missing Values", summary["Missing Values"])

    with col2:
        st.metric("Duplicate Rows", summary["Duplicate Rows"])
        st.metric("Memory (MB)", summary["Memory Usage (MB)"])

    st.divider()

    st.subheader("Preview")

    st.dataframe(
        df.head(10),
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    ai_summary = st.session_state.get(
        "ai_summary",
        "AI Insights have not been generated yet."
    )

    pdf_file = generate_pdf(
        summary,
        ai_summary
    )

    with open(pdf_file, "rb") as pdf:
        pdf_bytes = pdf.read()

    st.subheader("Executive Report")

    if st.session_state.get("ai_summary"):
        st.success("AI Executive Summary will be included in the downloaded report.")
    else:
        st.warning("Generate AI Insights first to include them in the report.")

    st.download_button(
        label="Download Executive Report",
        data=pdf_bytes,
        file_name="InsightFlow_Report.pdf",
        mime="application/pdf",
        use_container_width=True
    )