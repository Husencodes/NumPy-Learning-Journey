# This program demonstrates basic arithmetic operations in NumPy, including addition, subtraction, multiplication, and division.

import numpy as np

# Create a NumPy array
arr = np.array([10, 20, 30, 40])

# Add 10 to every element
print("Addition:", arr + 10)

# Subtract 5 from every element
print("Subtraction:", arr - 5)

# Multiply every element by 2
print("Multiplication:", arr * 2)

# Divide every element by 10
print("Division:", arr / 10)

'''
Which library is used for array arithmetic operations?
NumPy.

Which operator is used for multiplication?
*.
What is the result of arr + 10?
[20, 30, 40, 50].

What is the result of arr * 2?
[20, 40, 60, 80].

What is broadcasting?
Broadcasting automatically applies a scalar operation to every element of an array.

Why does division return decimal values?
NumPy's / operator performs true division and returns floating-point results.
'''
