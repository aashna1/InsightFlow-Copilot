def calculate_data_quality(df):

    score = 100

    total_cells = df.shape[0] * df.shape[1]

    missing = df.isnull().sum().sum()

    duplicates = df.duplicated().sum()

    constant_columns = 0

    for col in df.columns:

        if df[col].nunique(dropna=False) <= 1:
            constant_columns += 1

    if total_cells > 0:
        score -= (missing / total_cells) * 40

    if len(df) > 0:
        score -= (duplicates / len(df)) * 40

    if len(df.columns) > 0:
        score -= (constant_columns / len(df.columns)) * 20

    score = max(0, min(100, round(score)))

    return score