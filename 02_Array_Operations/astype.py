# Importing the NumPy library
import numpy as np

# Creating a NumPy array with integer values
arr = np.array([10, 20, 30, 40, 50])

# Displaying the original array
print(arr)

# Displaying the original array data type
print(arr.dtype)

# Converting the integer array into a float array
new_arr = arr.astype(float)

# Displaying the converted array
print(new_arr)

# Displaying the converted array data type
print(new_arr.dtype)
