import numpy as np

# Create a NumPy array to store student marks
marks = np.array([85, 90, 95])

# Create a NumPy array to store student attendance
attendance = np.array([90, 85, 98])

# Save multiple arrays into a compressed .npz file
# np.savez_compressed() reduces file size by compressing the data
# "student_data.npz" is the name of the file
# marks and attendance are the names given to the arrays
np.savez_compressed(
    "student_data.npz",
    marks=marks,
    attendance=attendance
)

# Load the compressed file
data = np.load("student_data.npz")

# Access and print the marks array
print("Marks:", data["marks"])

# Access and print the attendance array
print("Attendance:", data["attendance"])

# Close the loaded file to release system resources
data.close()
