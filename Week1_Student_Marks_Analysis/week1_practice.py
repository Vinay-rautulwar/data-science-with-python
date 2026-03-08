# Week 1 Practice - Python for Data Analysis

import pandas as pd
import numpy as np


print("===== QUESTION 1: Create Pandas DataFrame Manually =====")

data = {
    "Name": ["Alice", "Bob", "Charlie", "David"],
    "Age": [20, 21, 19, 22],
    "Marks": [85, 90, 78, 88]
}

df = pd.DataFrame(data)

print(df)



print("\n===== QUESTION 2: Handle Missing Values using fillna() =====")

data_missing = {
    "Name": ["Alice", "Bob", "Charlie", "David"],
    "Age": [20, np.nan, 19, 22],
    "Marks": [85, 90, np.nan, 88]
}

df_missing = pd.DataFrame(data_missing)

print("\nBefore handling missing values:")
print(df_missing)

# Fill missing numeric values with column mean
df_missing.fillna(df_missing.mean(numeric_only=True), inplace=True)

print("\nAfter handling missing values:")
print(df_missing)



print("\n===== QUESTION 3: Sort DataFrame by a Column =====")

sorted_df = df.sort_values(by="Marks")

print("\nData sorted by Marks:")
print(sorted_df)



print("\n===== QUESTION 4: Find Mean, Median, Mode of Numeric Columns =====")

print("\nMean:")
print(df.mean(numeric_only=True))

print("\nMedian:")
print(df.median(numeric_only=True))

print("\nMode:")
print(df.mode(numeric_only=True))