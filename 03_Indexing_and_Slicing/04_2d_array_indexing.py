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
