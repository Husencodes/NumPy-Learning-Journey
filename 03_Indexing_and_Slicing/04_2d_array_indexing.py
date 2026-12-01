'''1. What is a 2D array?
A 2D array is an array containing rows and columns.

2. How do you access a row in a 2D array?
Using arr[row_index].

3. How do you access a specific element in a 2D array?
Using arr[row_index, column_index].

4. What does arr[0, 1] represent?
It represents the element in the first row and second column.

5. What is the shape of this array?
(3, 3) — 3 rows and 3 columns.

'''

# Importing the NumPy library
import numpy as np

# Creating a 2D NumPy array with 3 rows and 3 columns
arr = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

# Accessing and printing the first row (index 0)
print("First row:", arr[0])

# Accessing and printing the second row (index 1)
print("Second row:", arr[1])

# Accessing the element at row 0 and column 1
print("Element:", arr[0, 1])

# Accessing the element at row 2 and column 2
print("Last element:", arr[2, 2])
