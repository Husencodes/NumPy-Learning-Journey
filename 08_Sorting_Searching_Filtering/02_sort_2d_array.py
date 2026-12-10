import numpy as np

#  Row-wise and Column-wise Sorting of 2D Array

# Create a 2D NumPy array
arr = np.array([
    [30, 10, 20],
    [60, 40, 50]
])

# Display the original array
print("Original Array:")
print(arr)

# Sort elements row-wise (axis=1)
print("Row-wise Sorting:")
print(np.sort(arr, axis=1))

# Sort elements column-wise (axis=0)
print("Column-wise Sorting:")
print(np.sort(arr, axis=0))



# 1. What is a 2D array?
#    A 2D array is an array containing rows and columns.

# 2. What is np.sort()?
#    It is a NumPy function used to sort array elements.

# 3. What is axis in NumPy?
#    Axis specifies the direction of an operation.

# 4. What is axis=1?
#    It performs sorting row-wise.

# 5. What is axis=0?
#    It performs sorting column-wise.

# 6. What is row-wise sorting?
#    Arranging elements in each row in ascending order.

# 7. What is column-wise sorting?
#    Arranging elements in each column in ascending order.
