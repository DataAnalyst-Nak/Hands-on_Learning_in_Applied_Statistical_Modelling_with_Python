import pandas as pd
import scipy.stats as stats

# Prepare the Data
data = {
'Smoking':      ['No', 'Yes', 'No', 'Yes', 'No', 'Yes'],
'Lung_Disease': [ 'No', 'Yes', 'No', 'Yes', 'Yes', 'No']

}

df = pd.DataFrame(data)

# Create a Contingency Table
contingency_table = pd.crosstab(df ['Smoking' ], df ['Lung_Disease' ])
print(contingency_table)
# Perform the Chi-square Test
chi2_statistic, p_value, degrees_of_freedom, expected = stats.chi2_contingency(contingency_table)

# Choose a Significance Level (Alpha)
alpha = 0.05

# Interpret the Results
if p_value < alpha:
    print ("Reject the null hypothesis. There is a significant relationship between Smoking and Lung Disease.")
else:
    print ("Fail to reject the null hypothesis. There is no significant relationship between Smoking and Lung Disease. ")

# Print the Chi-square Statistic, p-value, and Degrees of Freedom
print (f"Chi-Square Statistic: {chi2_statistic}")
print (f"P-Value: {p_value}")
print (f"Degrees of Freedom: {degrees_of_freedom}")