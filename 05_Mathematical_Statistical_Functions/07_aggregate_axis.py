# This program explains how to calculate the total sum, column sum, row sum, column mean, and row mean
# of a 2D NumPy array using the axis parameter.

import numpy as np

# Create a 2D NumPy array with 2 rows and 3 columns
arr = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

# Display the original array
print("Original Array:")
print(arr)

# Calculate the sum of all elements
print("Sum:", np.sum(arr))

# Calculate the sum of each column (axis=0)
print("Column Sum:", np.sum(arr, axis=0))

# Calculate the sum of each row (axis=1)
print("Row Sum:", np.sum(arr, axis=1))

# Calculate the mean of each column
print("Column Mean:", np.mean(arr, axis=0))

# Calculate the mean of each row
print("Row Mean:", np.mean(arr, axis=1))

'''
What is axis in NumPy?
Axis specifies the direction along which an operation is performed.

What does axis=0 mean?
It performs operations column-wise.

What does axis=1 mean?
It performs operations row-wise.

Which function calculates the sum?
np.sum().

Which function calculates the average?
np.mean().

What is the total sum of the given array?
210.

What is the column sum?
[50, 70, 90].

What is the row sum?
[60, 150].
'''
