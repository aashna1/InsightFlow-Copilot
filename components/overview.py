import streamlit as st
import pandas as pd
from utils.data_quality import calculate_data_quality

def show_overview(df, summary, raw_rows, clean_rows):
    """
    Displays the dataset overview section.
    """
    quality = calculate_data_quality(df)

    col1, col2 = st.columns(2)

    with col1:
        st.success("Dataset uploaded successfully.")

    with col2:
        duplicates_removed = raw_rows - clean_rows
        st.success(
            f"Dataset cleaned successfully ({duplicates_removed} duplicate rows removed)."
        )
 
    st.title("Dataset Overview")

    # -----------------------------
    # KPI Cards
    # -----------------------------
    row1_col1, row1_col2, row1_col3 = st.columns(3)

    with row1_col1:
        st.metric("📄 Rows", f"{summary['Rows']:,}")

    with row1_col2:
        st.metric("📊 Columns", summary["Columns"])

    with row1_col3:
        st.metric("💾 Memory (MB)", summary["Memory Usage (MB)"])


    row2_col1, row2_col2, row2_col3 = st.columns(3)

    with row2_col1:
        st.metric("❌ Missing Values", summary["Missing Values"])

    with row2_col2:
        st.metric("🗑 Duplicate Rows", summary["Duplicate Rows"])

    with row2_col3:
        st.metric("💚 Health Score", f"{quality}/100")



    st.divider()

    st.subheader("Dataset Summary")

    with st.expander("View Dataset Information", expanded=True):

        st.write(f"**Rows:** {summary['Rows']:,}")

        st.write(f"**Columns:** {summary['Columns']}")

        st.write(f"**Missing Values:** {summary['Missing Values']}")

        st.write(f"**Duplicate Rows:** {summary['Duplicate Rows']}")

        st.write(f"**Memory Usage:** {summary['Memory Usage (MB)']} MB")
        
    # -----------------------------
    # Dataset Preview
    # -----------------------------

    st.subheader("Dataset Preview")

    preview_rows = st.slider(
        "Rows to display",
        min_value=5,
        max_value=min(100, len(df)),
        value=10,
        step=5
    )

    st.dataframe(
        df.head(preview_rows),
        use_container_width=True,
        hide_index=True
    )
    st.divider()

    # -----------------------------
    # Column Information
    # -----------------------------
    st.subheader("Column Information")

    column_info = pd.DataFrame({
        "Column": df.columns,
        "Data Type": df.dtypes.astype(str),
        "Missing Values": df.isnull().sum().values,
        "Unique Values": df.nunique().values
    })

    st.dataframe(
        column_info,
        use_container_width=True,
        hide_index=True
    )