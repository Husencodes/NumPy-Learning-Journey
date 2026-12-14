import numpy as np

# Program: Find Unique Elements Using np.unique()

# Create a NumPy array with duplicate elements
arr = np.array([10, 20, 10, 30, 20, 40, 30])

# Find unique elements (remove duplicates)
result = np.unique(arr)

# Display the original array
print("Original:", arr)

# Display unique elements
print("Unique Elements:", result)


# 1. What is np.unique()?
# It is a NumPy function used to find unique elements in an array.

# 2. What are unique elements?
# Unique elements are distinct values that appear only once
# in the resulting collection.

# 3. Does np.unique() remove duplicates?
# Yes, it returns each distinct value only once.

# 4. Does np.unique() modify the original array?
# No, it returns a new array without modifying the original array.

# 5. Does np.unique() sort the elements?
# Yes, by default, it returns unique elements in sorted order.

# 6. What is the output of np.unique([5, 2, 5, 3, 2])?
# Output: [2 3 5]

# 7. What is the use of return_counts=True?
# It returns the number of occurrences of each unique element.

# 8. Can np.unique() work with a 2D array?
# Yes, it works with multidimensional arrays.
# By default, it flattens the array before finding unique elements.

# 9. What is the difference between np.unique() and np.nonzero()?
# np.unique() finds distinct values in an array.
# np.nonzero() finds the positions (indices) of non-zero values.
