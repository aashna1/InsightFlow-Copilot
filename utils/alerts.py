def generate_alerts(df):

    alerts = []

    missing = df.isnull().sum().sum()

    if missing:
        alerts.append(
            f"⚠ Dataset contains {missing} missing values."
        )

    duplicates = df.duplicated().sum()

    if duplicates:
        alerts.append(
            f"⚠ {duplicates} duplicate rows detected."
        )

    numeric = df.select_dtypes(include="number")

    if not numeric.empty:

        for col in numeric.columns:

            if numeric[col].std() == 0:
                alerts.append(
                    f"📊 '{col}' has no variation."
                )

            if numeric[col].max() > numeric[col].mean() * 5:
                alerts.append(
                    f"📈 Possible outliers in '{col}'."
                )

    categorical = df.select_dtypes(include="object")

    for col in categorical.columns:

        top = df[col].value_counts(normalize=True).max()

        if top > 0.90:

            alerts.append(
                f"📁 '{col}' is dominated by one category."
            )

    return alerts