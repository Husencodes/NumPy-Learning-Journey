# This program demonstrates element-wise addition in NumPy. It adds the corresponding
# elements of two arrays and stores the result in a new array.

import numpy as np

# Create the first NumPy array
a = np.array([10, 20, 30])

# Create the second NumPy array
b = np.array([1, 2, 3])

# Add corresponding elements of both arrays
result = a + b

# Display the first array
print("Array A:", a)

# Display the second array
print("Array B:", b)

# Display the addition result
print("Result:", result)

'''
What is element-wise operation?
An operation performed on corresponding elements of two arrays.

How do we add two NumPy arrays?
Using the + operator.

What is the result of [10, 20, 30] + [1, 2, 3]?
[11, 22, 33].

Can we multiply two NumPy arrays?
Yes, using the * operator.

What is the difference between scalar and array operations?
Scalar operations apply one value to every element, while array operations work on corresponding elements of two arrays.

'''
