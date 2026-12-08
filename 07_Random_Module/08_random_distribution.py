import numpy as np

# Generate Different Probability Distributions

# Generate 5 random values using uniform distribution
uniform = np.random.uniform(1, 10, 5)

# Generate 5 random values using normal distribution
normal = np.random.normal(0, 1, 5)

# Generate 5 random values using binomial distribution
binomial = np.random.binomial(10, 0.5, 5)

# Display the generated values
print("Uniform:", uniform)
print("Normal:", normal)
print("Binomial:", binomial)



# 1. What is probability distribution?
#    It describes how random values are distributed.

# 2. What is uniform distribution?
#    It is a distribution where all values in a given interval
#    have equal probability density.

# 3. What is normal distribution?
#    It is a bell-shaped distribution where values cluster
#    around the mean.

# 4. What is binomial distribution?
#    It represents the number of successes in a fixed number
#    of independent trials.

# 5. What is np.random.uniform()?
#    It generates random values from a uniform distribution.

# 6. What is np.random.normal()?
#    It generates random values from a normal distribution.

# 7. What is np.random.binomial()?
#    It generates random values from a binomial distribution.

# 8. What does 0.5 represent in binomial distribution?
#    It represents a 50% probability of success in each trial.
