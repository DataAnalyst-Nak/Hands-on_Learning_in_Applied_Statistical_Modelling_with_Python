import numpy as np
from scipy.stats import ttest_ind
import pandas as pd
import os

# Datasource
df = pd.read_csv(os.path.join(os.path.dirname(__file__),'data_sources\\demo.csv'))
# print(df.dtypes)

# # Convert to NumPy arrays
df['marital'] = np.where(df['marital']=='Married', 1, 0)
marital_status = np.array(df['marital'])
househole_income = np.array (df['income'])

# Perform two-sample t-test
t_statistic, p_value = ttest_ind(marital_status, househole_income)

# Output Results
print("t-statistic:", t_statistic)
print("p-value:", p_value)

# defind Significance level alpha (α)
alpha = 0.05


if p_value < alpha:
    print('Intepretion: There is a statistically significant difference in the average household income of Married and Unmarried.')
    print('Conclusion: Married are, on average, higher household income than Unmarried based on the sample data.')
else:
    print('Intepretion: There is nothing significant difference in the average household income of Married and Unmarried.')
    print('Conclusion: Married are, on average, not much higher household income than Unmarried based on the sample data.')
    
    
    