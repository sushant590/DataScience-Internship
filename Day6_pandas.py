import pandas as pd

# Load CSV file
data = pd.read_csv("student.csv")

print("Original Dataset")
print(data)

# Filter rows (Marks greater than 80)
filtered_data = data[data["Marks"] > 80]

print("\nStudents with Marks > 80")
print(filtered_data)

# Select columns
selected_columns = data[["Name", "Marks"]]

print("\nSelected Columns")
print(selected_columns)

# Sort dataset by Marks (Highest to Lowest)
sorted_data = data.sort_values(by="Marks", ascending=False)

print("\nSorted Dataset")
print(sorted_data)