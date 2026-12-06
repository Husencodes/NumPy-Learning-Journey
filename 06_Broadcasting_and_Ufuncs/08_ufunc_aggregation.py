# This program uses NumPy's ufunc methods to calculate the total sum, product, cumulative sum, and cumulative product of an array.

import numpy as np

# Create a NumPy array
arr = np.array([10, 20, 30, 40, 50])

# Calculate the total sum of all elements
print("Sum:", np.add.reduce(arr))

# Calculate the product of all elements
print("Product:", np.multiply.reduce(arr))

# Calculate the cumulative sum
print("Cumulative Sum:", np.add.accumulate(arr))

# Calculate the cumulative product
print("Cumulative Product:", np.multiply.accumulate(arr))


'''
1. What is the use of reduce() in NumPy?
It applies an operation to all array elements and returns a single result.

2. What is the use of accumulate()?
It performs an operation cumulatively and returns an array of intermediate results.

3. What is np.add.reduce()?
It calculates the sum of all elements in an array.

4. What is np.multiply.reduce()?
It calculates the product of all elements in an array.

5. What is the difference between reduce and accumulate?
Reduce returns a single value, whereas accumulate returns an array of intermediate values.

6. What is cumulative sum?
It is the running total of array elements.

'''
