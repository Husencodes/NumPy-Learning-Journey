import numpy as np

# Create a 2D array
arr = np.array([[1, 2, 3],
                [4, 5, 6]])

# Convert 2D array into 1D using flatten()
flat = arr.flatten()

# Convert 2D array into 1D using ravel()
rav = arr.ravel()

# Print original array
print("Original:")
print(arr)

# Print flattened array
print("Flatten:", flat)

# Print ravel array
print("Ravel:", rav)

''' 1.What is flattening?
Converting a multidimensional array into a 1D array.

2.Which function is used for flattening?
flatten().

3.What is the use of ravel()?
It converts a multidimensional array into a 1D array.

4.What is the main difference between flatten() and ravel()?
flatten() returns a copy, while ravel() returns a view when possible.

5.Which function is generally more memory-efficient?
ravel()'''
