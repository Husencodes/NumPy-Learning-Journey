# This program demonstrates NumPy Broadcasting between a 2D array and a 1D array.

import numpy as np

# Create a 2D array with 2 rows and 3 columns
a = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

# Create a 1D array with 3 elements
b = np.array([1, 2, 3])

# Add the 1D array to each row of the 2D array
result = a + b

# Display the original 2D array
print("Original Array:")
print(a)

# Display the broadcasting array
print("Broadcasting Array:")
print(b)

# Display the addition result
print("Result:")
print(result)

'''
What is broadcasting in NumPy?
Broadcasting allows operations between arrays of different but compatible shapes.

Which arrays are used in this program?
One 2D array and one 1D array.

What is the shape of array A?
(2, 3).

What is the shape of array B?
(3,).

What is the result of broadcasting?
[[11, 22, 33], [41, 52, 63]].

Does broadcasting create a manually repeated array?
No. NumPy handles broadcasting automatically.

What happens if array dimensions are incompatible?
NumPy raises a ValueError.

'''
