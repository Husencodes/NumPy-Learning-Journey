import numpy as np

# Program: Save a NumPy Array into a File Using np.save()

# Create a NumPy array
arr = np.array([10, 20, 30, 40, 50])

# Save the array into a .npy file
np.save("my_array.npy", arr)

# Display success message
print("Array saved successfully!")

# 1. What is np.save()?
# It is a NumPy function used to save an array into a file.

# 2. What is the extension of a NumPy binary file?
# .npy

# 3. What is the use of np.load()?
# It loads a saved NumPy array from a file.

# 4. What is the difference between np.save() and np.load()?
# - np.save() saves an array.
# - np.load() reads a saved array.
# 5. Does np.save() permanently store an array?
# Yes, it stores the array in a file so it can be accessed later.

# 6. What is the purpose of "my_array.npy"?
# It specifies the name of the file where the array is saved.

# 7. What is the difference between .npy and .txt?
# - .npy stores NumPy data in binary format.
# - .txt stores data in readable text format.
# 8. Can we save multiple arrays using NumPy?
# Yes, using np.savez().

# 9. Does np.save() modify the original array?
# No, it saves the array without modifying it.

# 10. Where is the file saved?
# By default, it is saved in the current working directory.
