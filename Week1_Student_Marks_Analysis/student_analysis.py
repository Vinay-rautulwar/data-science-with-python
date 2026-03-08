import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("StudentsPerformance.csv")

print("Dataset Loaded Successfully\n")

# Display first 5 rows
print("First 5 Records of Dataset:")
print(df.head())

print("\n----------------------------------")

# Check missing values
print("Missing Values in Dataset:")
print(df.isnull().sum())

print("\n----------------------------------")

# Remove missing values if any
df = df.dropna()

print("Data cleaned successfully")

print("\n----------------------------------")

# Calculate statistics for Math Score
math_avg = df["math score"].mean()
math_max = df["math score"].max()
math_min = df["math score"].min()

# Reading Score
reading_avg = df["reading score"].mean()
reading_max = df["reading score"].max()
reading_min = df["reading score"].min()

# Writing Score
writing_avg = df["writing score"].mean()
writing_max = df["writing score"].max()
writing_min = df["writing score"].min()

print("\n===== SCORE ANALYSIS =====")

print("\nMath Score")
print("Average:", math_avg)
print("Maximum:", math_max)
print("Minimum:", math_min)

print("\nReading Score")
print("Average:", reading_avg)
print("Maximum:", reading_max)
print("Minimum:", reading_min)

print("\nWriting Score")
print("Average:", writing_avg)
print("Maximum:", writing_max)
print("Minimum:", writing_min)

print("\n----------------------------------")

# Additional analysis (optional but good)
print("\nAverage Scores by Gender:")
print(df.groupby("gender")[["math score","reading score","writing score"]].mean())