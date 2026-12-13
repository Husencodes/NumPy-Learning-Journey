import numpy as np

# Program: 06_filtering_arrays
# Purpose: Filter elements from a NumPy array using conditions

# Create a NumPy array
arr = np.array([10, 20, 30, 40, 50, 60])

# Filter elements greater than 30
result1 = arr[arr > 30]

# Filter even numbers
result2 = arr[arr % 2 == 0]

# Filter elements between 20 and 50
result3 = arr[(arr >= 20) & (arr <= 50)]

# Display the original array
print("Original Array:", arr)

# Display filtered results
print("Elements Greater Than 30:", result1)
print("Even Numbers:", result2)
print("Elements Between 20 and 50:", result3)


# 1. What is array filtering in NumPy?
# Array filtering is the process of selecting elements from an array based on specific conditions.

# 2. Which technique is used for filtering arrays?
# Boolean indexing.

# 3. What is Boolean indexing?
# Boolean indexing is a technique used to select array elements using True and False conditions.

# 4. What is the purpose of %?
# It returns the remainder after division.

# 5. What is the purpose of &?
# It combines two conditions using the logical AND operation.

# 6. What is the difference between & and |?
# - & means AND (both conditions must be true).
# - | means OR (at least one condition must be true).
  
# 7. Does filtering modify the original array?
# No. It creates a new array containing the selected elements.

# 8. Can we filter an array using multiple conditions?
# Yes, we can use & for AND and | for OR. Each condition should be enclosed in parentheses.

# 9. What happens if no elements satisfy the condition?
# NumPy returns an empty array.

# 10. What is the output of arr[arr > 40]?
# [50 60]
