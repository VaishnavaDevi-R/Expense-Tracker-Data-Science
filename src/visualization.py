import matplotlib.pyplot as plt
import os

def create_visuals(df, category_summary, monthly_summary):
    os.makedirs("outputs", exist_ok=True)

    # -----------------------------
    # BAR CHART
    # -----------------------------
    plt.figure()
    category_summary.plot(kind='bar')
    plt.title("Category Spending")
    plt.savefig("outputs/category_spending.png")

    # -----------------------------
    # LINE CHART
    # -----------------------------
    plt.figure()
    monthly_summary.plot(kind='line', marker='o')
    plt.title("Monthly Trend")
    plt.savefig("outputs/monthly_trend.png")

    # -----------------------------
    # PIE CHART (FIXED 🔥)
    # -----------------------------
    expense_df = df[df['Type'] == 'Expense']
    pie = expense_df.groupby('Category')['Amount'].sum()

    plt.figure()
    pie.plot(kind='pie', autopct='%1.1f%%')
    plt.title("Expense Distribution")
    plt.ylabel("")
    plt.savefig("outputs/expense_distribution.png")

    print("📈 All visuals saved!")