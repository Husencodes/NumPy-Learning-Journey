import numpy as np

#  Find the Insertion Position Using searchsorted()

# Create a sorted NumPy array
arr = np.array([10, 20, 30, 40, 50])

# Find the insertion position of 35
result = np.searchsorted(arr, 35)

# Display the original array
print("Original Array:", arr)

# Display the insertion position
print("Insertion Position:", result)

# 1. What is np.searchsorted()?
# It is a NumPy function used to find the insertion position of an element in a sorted array.

# 2. What is the output of np.searchsorted(arr, 35)?
# The output is 3.

# 3. Does np.searchsorted() modify the original array?
# No, it only returns the insertion position.

# 4. Why should the array be sorted?
# Because searchsorted() is designed to find insertion positions in sorted arrays.

# 5. What is the default side value of np.searchsorted()?
# The default side value is 'left'.

# 6. What is the difference between searchsorted() and sort()?
# searchsorted() finds an insertion position, whereas sort() arranges array elements in ascending order.
