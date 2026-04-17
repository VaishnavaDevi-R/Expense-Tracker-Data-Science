from src.data_generator import generate_data
from src.data_cleaning import clean_data
from src.analysis import analyze_data
from src.visualization import create_visuals

def main():
    print("🚀 Running Expense Tracker Project...")

    # Step 1: Generate Data
    df = generate_data()

    # Step 2: Clean Data
    df = clean_data(df)

    # Step 3: Analyze
    category_summary, monthly_summary = analyze_data(df)

    # Step 4: Visualize
    create_visuals(df, category_summary, monthly_summary)

    print("✅ Project Completed Successfully!")

if __name__ == "__main__":
    main()