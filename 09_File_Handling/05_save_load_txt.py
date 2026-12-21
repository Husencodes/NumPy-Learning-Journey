import numpy as np

# Program: Save and Load a NumPy Array Using a Text File

# Create a NumPy array
arr = np.array([10, 20, 30, 40, 50])

# Save the array into a text file
np.savetxt("numbers.txt", arr, fmt="%d")

# Load the data from the text file
data = np.loadtxt("numbers.txt")

# Display the loaded data
print("Loaded Data:")
print(data)
