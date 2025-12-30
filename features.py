import pandas as pd

# Load cleaned data
df = pd.read_csv("cleaned_data.csv")

# Target
y = df["salary_in_usd"]

# Features (drop ONLY the target)
X = df.drop(columns=["salary_in_usd"])

# One-hot encode categorical columns
X = pd.get_dummies(X, drop_first=True)

# Combine back
final_df = pd.concat([X, y], axis=1)

final_df.to_csv("final_dataset.csv", index=False)

print("Feature engineering completed")
print("Final shape:", final_df.shape)

