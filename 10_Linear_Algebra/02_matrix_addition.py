import numpy as np

# Program: Matrix Addition and Subtraction Using NumPy

# Create the first 2D matrix
A = np.array([
    [10, 20],
    [30, 40]
])

# Create the second 2D matrix
B = np.array([
    [5, 10],
    [15, 20]
])

# Perform matrix addition
print("Addition:")
print(np.add(A, B))

# Perform matrix subtraction
print("Subtraction:")
print(np.subtract(A, B))
