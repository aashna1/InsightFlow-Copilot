import pandas as pd


def get_dataset_summary(df):

    summary = {

        "Rows": df.shape[0],
        "Columns": df.shape[1],
        "Missing Values": int(df.isnull().sum().sum()),
        "Duplicate Rows": int(df.duplicated().sum()),
        "Memory Usage (MB)": round(
            df.memory_usage(deep=True).sum() / 1024 / 1024,
            2
        )

    }

    return summary


def build_prompt(df, summary):

    sample_data = df.head(15).to_markdown(index=False)

    prompt = f"""
You are a Senior Business Intelligence Analyst.

Analyze the provided dataset and generate an executive report for business stakeholders.

Requirements:

1. Executive Summary
- Write 2–3 concise sentences summarizing the dataset.

2. Key Insights
- Provide exactly 4 bullet points.
- Focus only on meaningful business insights derived from the data.

3. Recommendations
- Provide exactly 3 actionable recommendations based on the analysis.

Rules:
- Keep the total response under 250 words.
- Use clear, professional business language.
- Base your insights only on the provided dataset.
- Do not repeat dataset statistics already provided.
- Do not use Markdown headings (#, ##, ###).
- Use only these plain headings:
  Executive Summary: 
  Key Insights:
  Recommendations:

=========================
DATASET SUMMARY
=========================

Rows: {summary["Rows"]}
Columns: {summary["Columns"]}
Missing Values: {summary["Missing Values"]}
Duplicate Rows: {summary["Duplicate Rows"]}
Memory Usage: {summary["Memory Usage (MB)"]} MB

=========================
SAMPLE DATA (FIRST 10 ROWS)
=========================

{sample_data}
"""
    return prompt