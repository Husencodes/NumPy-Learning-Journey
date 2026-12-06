# This program uses NumPy to compare two arrays element by element and find the maximum and minimum values.

import numpy as np

# Create two NumPy arrays
a = np.array([10, 20, 30, 40])
b = np.array([15, 20, 25, 45])

# Compare elements and check which is greater
print("Greater:", np.greater(a, b))

# Compare elements and check which is smaller
print("Less:", np.less(a, b))

# Check whether corresponding elements are equal
print("Equal:", np.equal(a, b))

# Find the maximum value from corresponding elements
print("Maximum:", np.maximum(a, b))

# Find the minimum value from corresponding elements
print("Minimum:", np.minimum(a, b))

'''
1. What is np.greater()?
It compares two arrays and returns True if the first element is greater than the second.

2. What is np.less()?
It checks whether elements in the first array are smaller than corresponding elements in the second array.

3. What is np.equal()?
It checks whether corresponding elements of two arrays are equal.

4. What is the use of np.maximum()?
It returns the maximum value from corresponding elements of two arrays.

5. What is the use of np.minimum()?
It returns the minimum value from corresponding elements of two arrays.

6. What is a Boolean array?
An array containing Boolean values such as True and False.
'''
