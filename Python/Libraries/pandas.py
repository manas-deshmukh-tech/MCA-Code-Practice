import pandas as pd

# Create a DataFrame
data = {
    "python": [96, 78, 88, 78],
    "dsa": [67, 67, 88, 67],
    "dbms": [76, 77, 76, 66],
    "network": [78, 67, 99, 45]
}

df = pd.DataFrame(data)

# Create a Series
ssmarks = pd.Series([78, 45, 78, 98])

print("Student Marks:")
print(df)

print("\nSS Marks:")
print(ssmarks)

# Calculate the average of each student
df["average"] = df[["python", "dsa", "dbms", "network"]].mean(axis=1)

print("\nDataFrame with Average:")
print(df)

# Remove the average column
df.drop(columns=["average"], inplace=True)

print("\nDataFrame after Removing Average:")
print(df)