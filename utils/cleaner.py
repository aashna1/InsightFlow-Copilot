import pandas as pd


def clean_dataset(df):

    df = df.copy()

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Standardize column names
    df.columns = (
        df.columns
        .str.strip()
        .str.replace(" ", "_")
    )

    # Fill missing numeric values
    numeric_columns = df.select_dtypes(include="number").columns

    for col in numeric_columns:
        df[col] = df[col].fillna(df[col].median())

    # Fill missing text values
    text_columns = df.select_dtypes(include="object").columns

    for col in text_columns:
        df[col] = df[col].fillna("Unknown")

    return df