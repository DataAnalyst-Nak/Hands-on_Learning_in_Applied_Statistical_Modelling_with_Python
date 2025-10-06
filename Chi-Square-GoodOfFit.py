import scipy.stats as stats
import numpy as np
# Step 2: Define the Observed Data
observed_data = np.array([115, 60, 20, 5]) # Observed counts for brown, blue,green, and hazel eyes, respectively
# Step 3: Define the Expected Theoretical Distribution
total_sample_size = 200 # Total number of individuals in the sample
expected_proportions = np.array([0.50, 0.30, 0.15, 0.05]) # Expected proportions
expected_data = expected_proportions * total_sample_size # Expected counts
# Step 4: Perform the Chi-square Goodness-of-Fit Test
chi_square_statistic, p_value = stats.chisquare(f_obs=observed_data,f_exp=expected_data)
# Step 5: Determine Degrees of Freedom
degrees_of_freedom = len(observed_data) - 1
# Step 6: Choose a Significance Level (Alpha)
alpha = 0.05
# Step 7: Interpret the Results
if p_value < alpha:
    print("Reject the null hypothesis. The observed distribution does not match the expected distribution.")
else:
    print("Fail to reject the null hypothesis. The observed distribution matches the expected distribution.")
# Step 8: Print the Chi-square Statistic, p-value, and Degrees of Freedom
print(f"Chi-Square Statistic: {chi_square_statistic}")
print(f"P-Value: {p_value}")
print(f"Degrees of Freedom: {degrees_of_freedom}")