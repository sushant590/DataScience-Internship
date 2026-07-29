import pandas as pd

# Load CSV file
data = pd.read_csv("day7_students.csv")

print("Dataset")
print(data)

# Total Marks
total_marks = data["Marks"].sum()
print("\nTotal Marks:", total_marks)

# Average Marks
average_marks = data["Marks"].mean()
print("Average Marks:", average_marks)

# Minimum Marks
minimum_marks = data["Marks"].min()
print("Minimum Marks:", minimum_marks)

# Maximum Marks
maximum_marks = data["Marks"].max()
print("Maximum Marks:", maximum_marks)

# Total Students
student_count = data["Marks"].count()
print("Total Students:", student_count)