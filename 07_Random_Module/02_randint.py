import numpy as np

# Program Name: Generate 5 Random Integers Using NumPy

# Generate 5 random integers between 1 and 99
numbers = np.random.randint(1, 100, size=5)

# Display the random integers
print("Random Integers:")
print(numbers)


# 1. What is NumPy?
#    NumPy is a Python library used for numerical computations.

# 2. What is np.random?
#    It is a NumPy module used to generate random values.

# 3. What is np.random.randint()?
#    It generates random integer values.

# 4. What does 1 represent?
#    It is the starting value (inclusive).

# 5. What does 100 represent?
#    It is the upper limit (exclusive).

# 6. What does size=5 represent?
#    It specifies that 5 random integers are generated.

# 7. Does randint() generate decimal values?
#    No, it generates integer values.
