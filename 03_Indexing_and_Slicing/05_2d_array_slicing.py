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
