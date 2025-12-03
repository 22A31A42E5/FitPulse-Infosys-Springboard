#Mounika 

import pandas as pd

# Load dataset saved by data_creation.py
csv_path = 'fitness_data.csv'
print(f"Loading dataset from '{csv_path}'...")
df = pd.read_csv(csv_path)

# Check missing values
print("Missing values before preprocessing:\n", df.isnull().sum())

print("\nFirst few rows before preprocessing:")
print(df.head())

# Convert fit_status from text to numeric: Fit -> 1, Not Fit -> 0
# Be robust to casing/formatting (e.g. 'fit', 'Fit', 'not fit', 'not_fit')
if df['fit_status'].dtype == object:
    s = df['fit_status'].astype(str).str.strip().str.lower()
    df['fit_status'] = s.map({
        'fit': 1,
        'not fit': 0,
        'not_fit': 0,
        'notfit': 0,
        'not': 0,
    })

print("\nValue counts for fit_status after mapping:")
print(df['fit_status'].value_counts())

print("\nData description:")
print(df.describe())

# Overwrite the same CSV so all other scripts use this standardized file
df.to_csv(csv_path, index=False)
print(f"\nPreprocessing complete. Saved standardized data to '{csv_path}'.")
