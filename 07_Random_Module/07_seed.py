import numpy as np

# Generate Reproducible Random Numbers Using NumPy Seed

# Set the random seed value
np.random.seed(42)

# Generate 5 random integers between 1 and 99
a = np.random.randint(1, 100, 5)

# Display the random numbers
print("Random Numbers:", a)

# 1. What is np.random.seed()?
#    It is used to initialize the random number generator.

# 2. What is the purpose of random seed?
#    It helps generate the same random sequence every time.

# 3. What does seed(42) mean?
#    It sets 42 as the initial seed value.

# 4. What is reproducibility?
#    Reproducibility means getting the same results when
#    the program is executed again under the same conditions.

# 5. Does seed(42) generate only the number 42?
#    No, it generates a repeatable sequence of random numbers.

# 6. What does randint(1, 100, 5) do?
#    It generates 5 random integers between 1 and 99.
