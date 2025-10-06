import numpy as np
import scipy.stats as stats
import pandas as pd
import os

# Load dataset
df_ = pd.read_csv(os.path.join(os.path.dirname(__file__),'data_sources\\Employee data.csv'))

# selected sample size - 213 of 474 population size
df = df_.sample(213, replace=False, random_state=42)
# print(df.head())
# print(df.shape)
# print(df.isnull().sum())
# print(df.dtypes)
# print(df['gender'].unique())
# print(df['salary'].min())
# print(df['salary'].mean())
# print(np.mean(df['salary']))
# print(df['salary'].max())

# Define the null and alternative hypotheses
H0 = "The average salary is equal to $35,000"
HA = "The average salary is not equal to $35,000"

# Calculate the sample mean
x_bar = df['salary'].mean()

# Calculate the standard deviation
std_dev = np.std(df['salary'])

# Number of samples
n = 213

# Define the population mean under the null hypothesis
# pop_mean = df_['salary'].mean()
pop_mean = 35_000

# Calculate the test statistic
t_stat = (x_bar - pop_mean) / (std_dev / np.sqrt(n) )

# Degrees of freedom
df = n - 1

# Calculate the p-value
p_value = stats.t.sf(t_stat, df)
    
# Significance level
significance_level = 0.05

# Make a decision about the null hypothesis
if p_value < significance_level:
    decision = "Conclusion: We reject the null hypothesis."
else:
    decision = "Conclusion: We fail to reject the null hypothesis."

# Report the results
print("Topic: Test the hypothesis for the average of height.")
print("Null Hypothesis:", H0)
print("Alternative Hypothesis:", HA)
print("Sample Mean:", x_bar)
print("Standard Deviation:", std_dev)
print("Test Statistic:", t_stat)
print("P-value:", p_value)
print(decision)