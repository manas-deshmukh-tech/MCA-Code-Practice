
# Install NumPy (run in terminal or Jupyter)
# pip install numpy

import numpy as np

# 1. Calculate Average Using Normal Python
marks = [78, 86, 53, 95]

total = 0
for i in marks:
    total = total + i

average = total / len(marks)
print("Average using Python:", average)


# 2. Calculate Average Using NumPy
marks = np.array([78, 86, 53, 95])

average = marks.mean()
print("Average using NumPy:", average)


# 3. 1D Array
marks = np.array([90])
print("1D Array:", marks)

marks = np.array([86, 78])
print("1D Array:", marks)


# 4. 2D Array
markss = np.array([
    [78, 57, 58, 23],
    [75, 47, 68, 83],
    [74, 67, 78, 27],
    [78, 57, 98, 93]
])

print("2D Array:")
print(markss)


# 5. Understanding Array Properties
marks = np.array([86, 78])

print("Dimensions:", marks.ndim)
print("Shape:", marks.shape)
print("Size:", marks.size)
print("Data Type:", marks.dtype)


# 6. Array Creation
print("Zeros:")
print(np.zeros((3, 3)))

print("Ones:")
print(np.ones((2, 5)))

print("Range:")
print(np.arange(1, 11))

print("Linspace:")
print(np.linspace(0, 100, 5))


# 7. Indexing and Slicing
marks = np.array([86, 78, 95, 88])

print("First Element:", marks[0])
print("Second Element:", marks[1])
print("All Elements:", marks)


# 8. Arithmetic Operations
print("Addition:", marks + 10)
print("Subtraction:", marks - 10)
print("Multiplication:", marks * 2)
print("Division:", marks / 10)


# 9. Aggregation Operations
print("Sum:", marks.sum())
print("Mean:", marks.mean())
print("Minimum:", marks.min())
print("Maximum:", marks.max())


# 10. Axis Operations
markss = np.array([
    [78, 57, 58, 23],
    [75, 47, 68, 83],
    [74, 67, 78, 27],
    [78, 57, 98, 93]
])

print("Column-wise Mean:", markss.mean(axis=0))
print("Row-wise Sum:", markss.sum(axis=1))


# 11. Student Performance Analysis
students = np.array(["manas", "swayam", "sahil", "shivam"])

smarks = np.array([
    [96, 78, 88, 78],
    [67, 67, 88, 67],
    [76, 77, 76, 66],
    [78, 67, 99, 45]
])

# Calculate average marks of each student
stud_avg = smarks.mean(axis=1)
print("Student Averages:", stud_avg)

# Find students scoring below 80 average
at_risk = students[stud_avg < 80]
print("At Risk Students:", at_risk)

# Count subjects in which each student scored below 50
failed = (smarks < 50).sum(axis=1)
print("Failed Subjects:", failed)

# Find highest marks in each subject
highest = smarks.max(axis=0)
print("Highest Marks in Each Subject:", highest)

# Find highest marks of each student
high = smarks.max(axis=1)
print("Highest Marks of Each Student:", high)
