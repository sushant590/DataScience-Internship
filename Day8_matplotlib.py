import pandas as pd
import matplotlib.pyplot as plt

# Load CSV file
data = pd.read_csv("day8_students.csv")

# ---------------------------
# Bar Chart
# ---------------------------
plt.figure(figsize=(6,4))
plt.bar(data["Name"], data["Marks"])
plt.title("Student Marks - Bar Chart")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

# ---------------------------
# Line Chart
# ---------------------------
plt.figure(figsize=(6,4))
plt.plot(data["Name"], data["Marks"], marker="o")
plt.title("Student Marks - Line Chart")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

# ---------------------------
# Pie Chart
# ---------------------------
plt.figure(figsize=(6,6))
plt.pie(
    data["Marks"],
    labels=data["Name"],
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Student Marks Distribution")
plt.show()