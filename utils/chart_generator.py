import pandas as pd
import plotly.express as px


def generate_charts(df):

    charts = []

    # -----------------------------
    # Detect Columns
    # -----------------------------

    numeric_cols = df.select_dtypes(include="number").columns.tolist()

    categorical_cols = df.select_dtypes(include=["object", "category"]).columns.tolist()

    datetime_cols = []

    for col in df.columns:

        try:

            converted = pd.to_datetime(df[col], errors="raise")

            if converted.notna().sum() > len(df) * 0.8:

                datetime_cols.append(col)

        except:

            pass

    # ---------------------------------------------------------
    # 1. Time Series
    # ---------------------------------------------------------

    if datetime_cols and numeric_cols:

        temp = df.copy()

        temp[datetime_cols[0]] = pd.to_datetime(temp[datetime_cols[0]])

        temp = temp.sort_values(datetime_cols[0])

        fig = px.line(
            temp,
            x=datetime_cols[0],
            y=numeric_cols[0],
            title=f"{numeric_cols[0]} Trend Over Time"
        )

        charts.append(fig)

    # ---------------------------------------------------------
    # 2. Histogram
    # ---------------------------------------------------------

    if numeric_cols:

        fig = px.histogram(
            df,
            x=numeric_cols[0],
            title=f"Distribution of {numeric_cols[0]}"
        )

        charts.append(fig)

    # ---------------------------------------------------------
    # 3. Box Plot
    # ---------------------------------------------------------

    if numeric_cols:

        fig = px.box(
            df,
            y=numeric_cols[0],
            title=f"Outlier Detection ({numeric_cols[0]})"
        )

        charts.append(fig)

    # ---------------------------------------------------------
    # 4. Category Comparison
    # ---------------------------------------------------------

    if categorical_cols and numeric_cols:

        temp = (
            df.groupby(categorical_cols[0])[numeric_cols[0]]
            .sum()
            .reset_index()
        )

        fig = px.bar(
            temp,
            x=categorical_cols[0],
            y=numeric_cols[0],
            title=f"{numeric_cols[0]} by {categorical_cols[0]}"
        )

        charts.append(fig)

    # ---------------------------------------------------------
    # 5. Scatter Plot
    # ---------------------------------------------------------

    if len(numeric_cols) >= 2:

        fig = px.scatter(
            df,
            x=numeric_cols[0],
            y=numeric_cols[1],
            title=f"{numeric_cols[0]} vs {numeric_cols[1]}"
        )

        charts.append(fig)

    # ---------------------------------------------------------
    # 6. Correlation Heatmap
    # ---------------------------------------------------------

    if len(numeric_cols) >= 3:

        corr = df[numeric_cols].corr()

        fig = px.imshow(
            corr,
            text_auto=True,
            aspect="auto",
            title="Correlation Matrix"
        )

        charts.append(fig)

    return charts