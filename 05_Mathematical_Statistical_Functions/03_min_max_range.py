# This program uses NumPy functions to find the smallest value, largest value, and range of an array.

import numpy as np

# Create a NumPy array
arr = np.array([15, 25, 35, 45, 55])

# Find the minimum value
print("Minimum:", np.min(arr))

# Find the maximum value
print("Maximum:", np.max(arr))

# Calculate the range (maximum - minimum)
print("Range:", np.ptp(arr))

'''
What is np.min()?
It finds the smallest element in an array.

What is np.max()?
It finds the largest element in an array.

What is range?
Range is the difference between the maximum and minimum values.

Which function is used to calculate range in NumPy?
np.ptp().

What is the range of the given array?
40.
'''
