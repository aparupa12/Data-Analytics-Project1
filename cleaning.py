import pandas as pd

# Load dataset
df = pd.read_csv("data.csv")

# Show first 5 rows
print(df.head())

# 1. Check missing values
print("Missing values:\n", df.isnull().sum())

# 2. Remove duplicates
df = df.drop_duplicates()

# 3. Fix date format (change column name if needed)
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

# 4. Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

print("Cleaning done ✅")