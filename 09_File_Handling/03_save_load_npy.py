import numpy as np

# Program: Save and Load a 2D NumPy Array

# Create a 2D NumPy array
arr = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

# Save the array into a .npy file
np.save("student_marks.npy", arr)

# Load the saved array from the file
data = np.load("student_marks.npy")

# Display the original array
print("Original Array:")
print(arr)

# Display the loaded array
print("Loaded Array:")
print(data)
