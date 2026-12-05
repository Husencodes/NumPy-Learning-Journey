# This program demonstrates four NumPy mathematical functions used 
#to modify decimal values: round(), floor(), ceil(), and trunc()

import numpy as np

# Create a NumPy array with decimal values
arr = np.array([1.234, 2.567, 3.891, 4.456])

# Display the original array
print("Original:", arr)

# Round values to 2 decimal places
print("Round:", np.round(arr, 2))

# Round values down to the nearest integer
print("Floor:", np.floor(arr))

# Round values up to the nearest integer
print("Ceil:", np.ceil(arr))

# Remove decimal parts without rounding
print("Truncate:", np.trunc(arr))

'''
What is np.round()?
It rounds values to the specified number of decimal places.

What is np.floor()?
It rounds values down to the nearest integer.

What is np.ceil()?
It rounds values up to the nearest integer.

What is np.trunc()?
It removes the decimal part without rounding.

What does np.round(arr, 2) mean?
It rounds array values to two decimal places.

What is the difference between floor and ceil?
Floor rounds down, whereas ceil rounds up.

'''
