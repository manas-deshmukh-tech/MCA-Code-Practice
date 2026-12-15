
import numpy as np
import pandas as pd

# NumPy
arr = np.array([10, 20, 30, 40, 50])

print("NumPy Array:")
print(arr)

print("Sum:", np.sum(arr))
print("Mean:", np.mean(arr))

# Pandas
data = {
    "Name": ["Manas", "Rahul", "Amit"],
    "Marks": [85, 90, 78]
}

df = pd.DataFrame(data)

print("\nPandas DataFrame:")
print(df)

print("\nAverage Marks:")
print(df["Marks"].mean())
