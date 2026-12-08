import numpy as np

# Shuffle and Permutation of NumPy Arrays

# Create a NumPy array
arr = np.array([1, 2, 3, 4, 5])

# Shuffle modifies the original array
np.random.shuffle(arr)

# Display the shuffled array
print("Shuffled Array:", arr)

# Create another NumPy array
a = np.array([10, 20, 30, 40, 50])

# Permutation returns a shuffled copy without changing original array
result = np.random.permutation(a)

# Display original and shuffled arrays
print("Original:", a)
print("Permutation:", result)

# Viva Questions:
# 1. What is np.random.shuffle()?
#    It randomly rearranges elements of an array in place.

# 2. What is np.random.permutation()?
#    It returns a randomly rearranged copy of an array.

# 3. Does shuffle() modify the original array?
#    Yes, it modifies the original array.

# 4. Does permutation() modify the original array?
#    No, it returns a new shuffled array.

# 5. What is the difference between shuffle() and permutation()?
#    Shuffle modifies the original array, whereas permutation returns
#    a shuffled copy.

# 6. Are the results always the same?
#    No, the order usually changes every execution.
