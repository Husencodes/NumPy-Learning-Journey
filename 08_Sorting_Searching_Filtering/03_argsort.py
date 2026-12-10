import numpy as np

# Finding Sorted Indices Using argsort()

# Create a NumPy array
arr = np.array([40, 10, 30, 20])

# Find the indices that sort the array in ascending order
result = np.argsort(arr)

# Display the original array
print("Original:", arr)

# Display the sorted indices
print("Sorted Indices:", result)

# Display sorted values using the sorted indices
print("Sorted Values:", arr[result])




# 1. What is np.argsort()?
#    It returns the indices that would sort an array.

# 2. What is an index in NumPy?
#    An index represents the position of an element in an array.

# 3. Does argsort() return sorted values?
#    No, it returns the indices of sorted elements.

# 4. What is the default sorting order of argsort()?
#    Ascending order.

# 5. How can we get sorted values using argsort()?
#    By using arr[np.argsort(arr)].

# 6. What is the difference between sort() and argsort()?
#    sort() returns sorted values, whereas argsort() returns sorted indices.
