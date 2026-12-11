import numpy as np

# Program: Find Positions and Values Using np.where()

# Create a NumPy array
arr = np.array([10, 20, 30, 40, 50])

# Find the positions of elements greater than 25
result = np.where(arr > 25)

# Display the original array
print("Original:", arr)

# Display the positions of matching elements
print("Positions:", result)

# Display the actual values at those positions
print("Values:", arr[result])

# 1. What is np.where()?
# np.where() is a NumPy function used to find the indexes of elements that satisfy a given condition.

# 2. What is the output of np.where(arr > 25)?
# It returns the indexes [2, 3, 4] (inside a tuple).

# 3. Does np.where() modify the original array?
# No, it only returns the positions of matching elements.

# 4. What is the use of arr[result]?
# It retrieves the actual values using the indexes stored in result.

# 5. Can np.where() work with multiple conditions?
# Yes, using logical operators such as & (AND) and | (OR).

# 6. What is the difference between np.where() and np.searchsorted()?  
# - np.where() finds positions that satisfy a condition.
# - np.searchsorted() finds the insertion position of a value in a sorted array.
