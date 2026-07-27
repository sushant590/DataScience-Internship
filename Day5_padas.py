import pandas as pd

# Load CSV file
data = pd.read_csv("student.csv")

print("Original Dataset")
print(data)

# Handle Missing Values
data["Age"] = data["Age"].fillna(data["Age"].mean())

# Remove Duplicate Records
data = data.drop_duplicates()

# Correct Data Types
data["Age"] = data["Age"].astype(int)

print("\nCleaned Dataset")
print(data)

print("\nData Types")
print(data.dtypes)