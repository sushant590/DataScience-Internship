import pandas as pd

# Load CSV dataset
data = pd.read_csv("students.csv")

# View first rows
print("----- First 5 Rows -----")
print(data.head())

# View Rows and Columns
print("\n----- Rows and Columns -----")
print(data.shape)

# View Column Names
print("\n----- Column Names -----")
print(data.columns)

# View Dataset Information
print("\n----- Dataset Information -----")
data.info()