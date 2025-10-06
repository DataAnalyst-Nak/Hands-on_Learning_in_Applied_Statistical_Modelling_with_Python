import numpy as np
from scipy.stats import ttest_ind

# Sample Data
men = [175, 180, 185, 190, 195, 170, 165, 160, 155, 150]
women = [160, 165, 170, 175, 180, 155, 150, 145, 140, 135]

# Convert to NumPy arrays
men_heights = np.array(men)
women_heights = np.array (women)

# Perform two-sample t-test
t_statistic, p_value = ttest_ind(men_heights, women_heights)

# Output Results
print("t-statistic:", t_statistic)
print("p-value:", p_value)

# defind Significance level alpha (α)
alpha = 0.05


if p_value < alpha:
    print('Intepretion: There is a statistically significant difference in the average height of men and women.')
    print('Conclusion: Men are, on average, taller than women based on the sample data.')
else:
    print('Intepretion: There is nothing significant difference in the average height of men and women.')
    print('Conclusion: Men are, on average, not much taller than women based on the sample data.')
    
    
    
