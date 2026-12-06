# This program demonstrates Broadcasting in NumPy. Broadcasting allows NumPy to
# perform arithmetic operations between arrays and individual values (scalars).

import numpy as np

# Create a NumPy array
a = np.array([10, 20, 30])

# Create a scalar value
b = 5

# Add the scalar to every element of the array
result = a + b

# Print the original array
print("Array:", a)

# Print the scalar value
print("Scalar:", b)

# Print the result
print("Result:", result)


'''
What is broadcasting in NumPy?
Broadcasting allows arithmetic operations between arrays of different shapes or between an array and a scalar.

What is a scalar?
A scalar is a single numerical value.

What is the use of broadcasting?
It performs operations on array elements without manually repeating values.

What is the result of [10, 20, 30] + 5?
[15, 25, 35].

Does broadcasting require manually repeating the scalar?
No, NumPy handles it automatically.
'''
