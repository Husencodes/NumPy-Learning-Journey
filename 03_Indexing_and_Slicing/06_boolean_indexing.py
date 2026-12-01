''' 

1. What is Filtering?
- Filtering is used to select specific elements from an array based on a condition.
- It returns only the elements that satisfy the given condition.

2.What is Boolean indexing?
Boolean indexing is a technique used to access array elements using Boolean conditions (True or False).

3. What does % mean in Python?
It is the modulus operator, which returns the remainder after division.



'''


# Importing the NumPy library
import numpy as np

# Creating a NumPy array with 6 elements
arr = np.array([10, 25, 30, 45, 50, 65])

# Filtering and displaying values greater than 30
print("Values greater than 30:")
print(arr[arr > 30])

# Filtering and displaying even numbers
print("Even numbers:")
print(arr[arr % 2 == 0])
