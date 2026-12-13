import numpy as np

# Program: Find Non-Zero Elements Using np.nonzero()

# Create a NumPy array
arr = np.array([0, 10, 0, 20, 30, 0])

# Find the positions of non-zero elements
result = np.nonzero(arr)

# Display the original array
print("Original:", arr)

# Display the positions of non-zero elements
print("Non-zero positions:", result)

# Display the actual non-zero values
print("Non-zero values:", arr[result])

# 1. What is np.nonzero()?
# It is a NumPy function used to find the positions of non-zero elements in an array.

# 2. What is the output of np.nonzero(arr)?
# (array([1, 3, 4]),)

# 3. Does np.nonzero() return positions or values?
# It returns the positions (indexes) of non-zero elements.

# 4. How can we get the actual non-zero values?
# By using arr[result].

# 5. Does np.nonzero() modify the original array?
# No, it does not modify the original array.

# 6. What happens if all elements are zero?
# It returns an empty index array.

# 7. Can np.nonzero() work with a 2D array?
# Yes, it returns the row and column indexes of non-zero elements.

# 8. What is the difference between np.where() and np.nonzero()?  
# - np.where() finds positions based on a given condition.
# - np.nonzero() finds positions of non-zero elements.
