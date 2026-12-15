
import numpy as np
import pandas as pd

# NumPy
arr = np.array([45, 67, 89, 76, 92])

print("Original Array:")
print(arr)

print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Sorted Array:", np.sort(arr))

# Pandas
data = {
    "Name": ["Manas", "Rahul", "Amit", "Sneha"],
    "Marks": [85, 72, 90, 65]
}

df = pd.DataFrame(data)

print("\nStudent Data:")
print(df)

# Add Grade column
df["Grade"] = df["Marks"].apply(
    lambda marks: "A" if marks >= 80 else "B"
)

print("\nStudent Grades:")
print(df)

# Display students scoring above 75
print("\nStudents scoring above 75:")
print(df[df["Marks"] > 75])
