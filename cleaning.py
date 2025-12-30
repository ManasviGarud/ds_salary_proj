import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df=pd.read_csv("ds_salaries.csv")

df.drop(columns=["Unnamed: 0","salary","salary_currency"], inplace=True)

print("missing values:\n", df.isnull().sum())

experience_map = {
    "EN": 0,
    "MI": 1,
    "SE": 2,
    "EX": 3
}
df["experience_level"] = df["experience_level"].map(experience_map)

employment_map = {
    "PT": 0,
    "FT": 1,
    "CT": 2,
    "FL": 3
}
df["employment_type"] = df["employment_type"].map(employment_map)

company_size_map = {
    "S": 0,
    "M": 1,
    "L": 2
}
df["company_size"] = df["company_size"].map(company_size_map)

# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

print("Cleaning completed. Saved as cleaned_data.csv")
print(df.head())

plt.figure()
sns.histplot(df["salary_in_usd"], bins=30)
plt.title("Salary Distribution (USD)")
plt.show()

plt.figure()
sns.boxplot(x="experience_level", y="salary_in_usd", data=df)
plt.title("Salary vs Experience Level")
plt.show()

plt.figure()
sns.boxplot(x="remote_ratio", y="salary_in_usd", data=df)
plt.title("Salary vs Remote Ratio")
plt.show()

plt.figure()
sns.boxplot(x="company_size", y="salary_in_usd", data=df)
plt.title("Salary vs Company Size")
plt.show()



