import numpy as np

# Program: Display Matrix Properties Using NumPy Attributes

# Create a 2D NumPy matrix
A = np.array([
    [1, 2],
    [3, 4]
])

# Display the original matrix
print("Matrix A:")
print(A)

# Display the shape of the matrix (rows, columns)
print("Shape:", A.shape)

# Display the number of dimensions
print("Dimensions:", A.ndim)

# Display the data type of array elements
print("Data Type:", A.dtype)

# 1. What is a NumPy array?
# A NumPy array is a collection of elements of the same data type.

# 2. What is a matrix?
# A matrix is a two-dimensional arrangement of elements in rows and columns.

# 3. What is the use of shape?
# It returns the number of rows and columns in an array.

# 4. What is the use of ndim?
# It returns the number of dimensions of an array.

# 5. What is the use of dtype?
# It returns the data type of array elements.

# 6. What is the output of A.size?
# 4, because the matrix contains four elements.

# 7. What is the difference between shape and ndim?
# - shape returns the size of each dimension.
# - ndim returns the total number of dimensions.
# 8. What is a 2D array?
# A 2D array is an array arranged in rows and columns.

# 9. Is shape a function or an attribute?
# It is an attribute, so we use A.shape, not A.shape().

# 10. What is the difference between size and itemsize?
# - size returns the total number of elements.
# - itemsize returns the memory occupied by one element in bytes.
