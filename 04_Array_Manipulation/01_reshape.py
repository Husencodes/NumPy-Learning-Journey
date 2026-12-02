import numpy as np

# Create a 1D array
arr = np.array([1, 2, 3, 4, 5, 6])

# Convert 1D array into 2D array (2 rows, 3 columns)
new_arr = arr.reshape(2, 3)

# Print original array
print("Original Array:")
print(arr)

# Print reshaped array
print("Reshaped Array:")
print(new_arr)

# Print the shape of the new array
print("New Shape:", new_arr.shape)


'''1.What is reshaping in NumPy?
Changing the dimensions of an array without changing its elements.

2.Which function is used to reshape an array?
reshape().

3.What does reshape(2, 3) mean?
2 rows and 3 columns.

4.What is the use of .shape?
It returns the dimensions of an array.

5.Can we reshape 6 elements into 3 rows and 2 columns?
Yes.

6.Can we reshape 6 elements into 2 rows and 4 columns?
No, because 8 elements are required. 

'''
