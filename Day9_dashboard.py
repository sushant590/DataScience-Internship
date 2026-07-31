# ==================================
# Day 9 - Mini Dashboard
# ==================================

import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("student.csv")

# Display Dataset
print("Student Dataset")
print(df)

# Data Analysis
print("\n----- Data Analysis -----")
print("Total Marks :", df["Marks"].sum())
print("Average Marks :", df["Marks"].mean())
print("Minimum Marks :", df["Marks"].min())
print("Maximum Marks :", df["Marks"].max())
print("Total Students :", df["Marks"].count())

# Dashboard
plt.figure(figsize=(12,8))

# Bar Chart
plt.subplot(2,2,1)
plt.bar(df["Name"], df["Marks"])
plt.title("Bar Chart")
plt.xlabel("Student")
plt.ylabel("Marks")

# Line Chart
plt.subplot(2,2,2)
plt.plot(df["Name"], df["Marks"], marker="o")
plt.title("Line Chart")
plt.xlabel("Student")
plt.ylabel("Marks")

# Pie Chart
plt.subplot(2,2,3)
plt.pie(df["Marks"],
        labels=df["Name"],
        autopct="%1.1f%%",
        startangle=90)
plt.title("Pie Chart")

# Summary
plt.subplot(2,2,4)
plt.axis("off")

summary = f"""
Mini Dashboard

Total Marks : {df['Marks'].sum()}

Average Marks : {df['Marks'].mean():.2f}

Minimum Marks : {df['Marks'].min()}

Maximum Marks : {df['Marks'].max()}

Total Students : {df['Marks'].count()}
"""

plt.text(0,0.5,summary,fontsize=12)

plt.tight_layout()
plt.show()