# ---------------------------
# Import Pandas
# ---------------------------
import pandas as pd

# ---------------------------
# Load Dataset
# ---------------------------
df = pd.read_csv("Day10_student.csv")

# ---------------------------
# Display Original Dataset
# ---------------------------
print("Original Dataset")
print(df)

# ---------------------------
# Clean Dataset
# ---------------------------

# Remove duplicate rows
df = df.drop_duplicates()

# Remove rows with missing values
df = df.dropna()

# ---------------------------
# Display Cleaned Dataset
# ---------------------------
print("\nCleaned Dataset")
print(df)

# ---------------------------
# Export Cleaned Dataset
# ---------------------------
df.to_csv("Day10_cleaned_student.csv", index=False)

print("\nCleaned dataset saved successfully as 'Day10_cleaned_student.csv'")