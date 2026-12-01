# Importing the NumPy library
import numpy as np

# Creating a NumPy array with 6 elements
arr = np.array([10, 20, 30, 40, 50, 60])

# Accessing the first three elements (index 0 to 2)
print("First three:", arr[0:3])

# Accessing middle elements (index 2 to 4)
print("Middle elements:", arr[2:5])

# Accessing elements from index 2 to the end
print("From index 2:", arr[2:])

# Accessing elements from the beginning up to index 3
print("Before index 4:", arr[:4])

# Accessing every second element
print("Every second:", arr[::2])
