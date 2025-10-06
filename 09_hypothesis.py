import numpy as np
import scipy.stats as stats
from scipy.stats import ttest_ind
import pandas as pd
import os

# Load dataset
df_ = pd.read_csv(os.path.join(os.path.dirname(__file__),'data_sources\\Employee data.csv'))

# selected sample size - 213 of 474 population size
df = df_.sample(213, replace=False, random_state=42)


male_avg = df[df["gender"]=='Male']['salary']
female_avg = df[df["gender"]=='Female']['salary']


# Define the null and alternative hypotheses
H0 = "The average salary of male employees is equal to the average salary of female employees."
HA = "The average salary of male employees is not equal to the average salary of female employees."


# Perform two-sample t-test
t_statistic, p_value = ttest_ind(male_avg, female_avg)
    
# Significance level
significance_level = 0.05

# Make a decision about the null hypothesis
if p_value < significance_level:
    decision = "Conclusion: We reject the null hypothesis."
else:
    decision = "Conclusion: We fail to reject the null hypothesis."

# Report the results
print("Topic: Do male and female employees have different average salaries?")
print("Null Hypothesis:", H0)
print("Alternative Hypothesis:", HA)
# print("Sample Mean salary of Male:", male_avg.mean())
# print("Sample Mean salary of Female:", female_avg.mean())
# print("Standard Deviation salary of Male:", male_avg.std())
# print("Standard Deviation salary of Female:", female_avg.std())
print("Test Statistic:", t_statistic)
print("P-value:", p_value)
print(decision)