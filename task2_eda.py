
import pandas as pd

# Load CSV file
df = pd.read_csv("sales.csv")

# Display original data
print("Original Dataset:")
print(df)

# Check dataset shape
print("\nDataset Shape:")
print(df.shape)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Clean missing values
df["Sales"] = df["Sales"].fillna(df["Sales"].mean())

# Display cleaned data
print("\nCleaned Dataset:")
print(df)

# Display mean values
print("\nMean Values:")
print(df.mean(numeric_only=True))

# Check missing values after cleaning
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())
