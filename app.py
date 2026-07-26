import streamlit as st
import pandas as pd

from utils.data_loader import load_dataset

from components.overview import show_overview
from components.charts import show_charts
from components.ai_summary import show_ai_summary
from components.chat import show_chat
from components.report_page import show_reports

def load_css():

    with open("assets/css/style.css") as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="InsightFlow Copilot",
    page_icon="📊",
    layout="wide"
)


load_css()

st.markdown("""
# 📊 InsightFlow Copilot

### AI-Powered Business Intelligence Platform

Transform raw CSV files into interactive dashboards, AI-powered insights, and executive reports in seconds.
""")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("⚡ AI Engine", "Groq")

with col2:
    st.metric("📊 Visualizations", "Interactive")

with col3:
    st.metric("📄 Reports", "PDF")

st.divider()


# -----------------------------
# File Upload
# -----------------------------
uploaded_file = st.file_uploader(
    "Upload your CSV file",
    type=["csv"]
)

# If no file is uploaded, show welcome screen
if uploaded_file is None:

    with st.sidebar:

        st.title("📊 InsightFlow Copilot")

        st.markdown("---")

        st.info("👋 Welcome!")

        st.write(
            "Upload a CSV dataset to unlock AI-powered analysis."
        )

        st.markdown("---")

        st.subheader("✨ Features")

        st.markdown("""
- Smart Dashboard
- Automatic Charts
- AI Executive Summary
- Ask AI
- Executive Reports
""")

        st.markdown("---")

        st.caption("Version 2.0")

    st.stop()

# -----------------------------
# Load Dataset
# -----------------------------

df, raw_rows, clean_rows, summary = load_dataset(uploaded_file)

with st.sidebar:

    st.title("📊 InsightFlow Copilot")

    st.markdown("---")

    st.subheader("Current Dataset")

    st.write(f"**Name:** {uploaded_file.name}")

    file_size = uploaded_file.size / (1024 * 1024)

    st.write(f"**Size:** {file_size:.2f} MB")

    st.markdown("---")

    st.subheader("Dataset Stats")

    st.metric("Rows", f"{summary['Rows']:,}")
    st.metric("Columns", summary["Columns"])
    st.metric("Missing Values", summary["Missing Values"])

    st.markdown("---")

    st.success("Ready for Analysis")

    st.markdown("---")

    st.subheader("Tech Stack")

    st.markdown("""
- Python
- Streamlit
- Plotly
- Groq AI
""")

    st.markdown("---")

    st.caption("InsightFlow Copilot v2.0")

# -----------------------------
# Tabs
# -----------------------------
overview_tab, charts_tab, ai_tab, chat_tab, reports_tab = st.tabs(
    [
        "Overview",
        "Visualizations",
        "AI Insights",
        "Ask AI",
        "Reports"
    ]
)

# -----------------------------
# Overview
# -----------------------------
with overview_tab:
    show_overview(df, summary, raw_rows, clean_rows)

# -----------------------------
# Charts
# -----------------------------
with charts_tab:
    show_charts(df)

# -----------------------------
# AI Summary
# -----------------------------
with ai_tab:
    show_ai_summary(df, summary)

# -----------------------------
# Ask AI
# -----------------------------
with chat_tab:
    show_chat(df)

# -----------------------------
# Reports
# -----------------------------
with reports_tab:
    show_reports(df, summary)