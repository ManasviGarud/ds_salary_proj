import pandas as pd

# Load dataset
df = pd.read_csv("ds_salaries.csv")

# Basic checks
print("Shape:", df.shape)
print("\nColumns:\n", df.columns)
print("\nFirst 5 rows:\n", df.head())