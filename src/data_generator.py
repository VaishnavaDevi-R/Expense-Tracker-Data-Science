import pandas as pd
import numpy as np
import os

def generate_data():
    os.makedirs("data", exist_ok=True)

    np.random.seed(42)

    categories = ['Food', 'Travel', 'Rent', 'Shopping', 'Bills', 'Entertainment']
    types = ['Expense', 'Income']

    data = []

    for i in range(200):
        data.append([
            pd.Timestamp('2024-01-01') + pd.Timedelta(days=np.random.randint(0, 90)),
            np.random.choice(categories),
            np.random.randint(100, 5000),
            np.random.choice(types, p=[0.8, 0.2])
        ])

    df = pd.DataFrame(data, columns=['Date', 'Category', 'Amount', 'Type'])
    df.to_csv("data/expenses.csv", index=False)

    print("✅ Synthetic data created!")
    return df