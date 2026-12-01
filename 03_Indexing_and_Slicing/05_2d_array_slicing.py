'''1. What is 2D array slicing?
It is the process of extracting specific rows and columns from a two-dimensional array.

2. What does : mean in NumPy slicing?
It selects all elements along that particular axis.

3. What does arr[:, 0:2] mean?
It selects all rows and the first two columns.

4. What does arr[0:2, :] mean?
It selects the first two rows and all columns.

5. What is the difference between arr[0:2] and arr[0:2, :]?
For this 2D array, both select the first two rows and all columns.

'''


# Importing the NumPy library
import numpy as np

# Creating a 2D NumPy array with 3 rows and 3 columns
arr = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

# Accessing the first two rows and all columns
print("First two rows:")
print(arr[0:2, :])

# Accessing all rows and the first two columns
print("First two columns:")
print(arr[:, 0:2])

# Accessing selected elements from rows 0 to 1 and columns 1 to 2
print("Selected elements:")
print(arr[0:2, 1:3])
