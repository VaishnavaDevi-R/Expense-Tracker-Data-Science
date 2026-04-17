def analyze_data(df):
    # Category-wise spending
    category_summary = df.groupby('Category')['Amount'].sum()

    # Monthly trend
    monthly_summary = df.groupby('Month')['Amount'].sum()

    print("\n📊 Category Summary:\n", category_summary)
    print("\n📈 Monthly Summary:\n", monthly_summary)

    return category_summary, monthly_summary