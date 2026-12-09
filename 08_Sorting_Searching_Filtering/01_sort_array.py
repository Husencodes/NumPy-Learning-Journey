import numpy as np

# Sorting Array in Ascending and Descending Order

# Create a NumPy array
arr = np.array([50, 10, 40, 20, 30])

# Sort elements in ascending order
ascending = np.sort(arr)

# Sort elements in descending order using slicing
descending = np.sort(arr)[::-1]

# Display the original array
print("Original:", arr)

# Display ascending order
print("Ascending:", ascending)

# Display descending order
print("Descending:", descending)


# 1. What is sorting?
#    Sorting means arranging elements in a particular order.

# 2. What is np.sort()?
#    It is a NumPy function used to sort array elements.

# 3. What is ascending order?
#    Arranging elements from smallest to largest.

# 4. What is descending order?
#    Arranging elements from largest to smallest.

# 5. What does [::-1] mean?
#    It reverses the order of array elements.

# 6. Does np.sort() modify the original array?
#    No, it returns a sorted copy of the array.
