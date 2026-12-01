# Importing the NumPy library
import numpy as np

# Creating a NumPy array with 5 elements
arr = np.array([10, 20, 30, 40, 50])

# Accessing and printing the first element (index 0)
print("First element:", arr[0])

# Accessing and printing the second element (index 1)
print("Second element:", arr[1])

# Accessing and printing the last element (index 4)
print("Last element:", arr[4])

# Accessing and printing the third element (index 2)
print("Third element:", arr[2])

''' 1. What is indexing in NumPy?
Indexing is the process of accessing individual elements from an array
using their index numbers.

2. Does NumPy indexing start from 0 or 1?
NumPy indexing starts from 0.

3. How do you access the last element of an array?
Using arr[-1].

4. What happens if we access an invalid index?
NumPy raises an IndexError.
'''
