# This program uses NumPy to calculate Sine, Cosine, and Tangent values for different angles.

import numpy as np

# Create an array of angles in degrees
angles = np.array([0, 30, 45, 60, 90])

# Convert degrees into radians
radians = np.deg2rad(angles)

# Calculate sine values
print("Sine:", np.sin(radians))

# Calculate cosine values
print("Cosine:", np.cos(radians))

# Calculate tangent values
print("Tangent:", np.tan(radians))

'''
1. What are trigonometric functions?
Trigonometric functions calculate relationships between angles and sides of a triangle.

2. What is np.deg2rad()?
It converts angles from degrees into radians.

3. Why do we convert degrees into radians?
Because NumPy's trigonometric functions accept angles in radians.

4. Name three trigonometric functions in NumPy.
np.sin(), np.cos(), and np.tan().
'''
