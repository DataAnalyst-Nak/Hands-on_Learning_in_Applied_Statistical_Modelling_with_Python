import pandas as pd
from scipy.stats import f_oneway
import matplotlib.pyplot as plt
import seaborn as sns
import os
import numpy as np

os.system("cls")
# Load the dataset
excel_path = os.path.join(os.getcwd(), 'data_sources', 'demo.csv')
df = pd.read_csv(excel_path)

df['gender'] = pd.to_numeric(np.where(df['gender'] == "Female", 0, 1), errors='coerce')

# Group data for ANOVA
grouped_data = [group["income"].values for _, group in df.groupby("gender")]

# Perform one-way ANOVA
f_statistic, p_value = f_oneway(*grouped_data)

# Display the ANOVA results
print("F-statistic:", f_statistic)
print("p-value:", p_value)

if p_value < 0.05:
    print("Result: Reject the null hypothesis - significant differences gender.")
else:
    print("Result: Fail to reject the null hypothesis - no significant difference found among gender.")
    
# ------------------------------
# Visualization: Box Plot
# ------------------------------
plt.figure(figsize=(7, 5))
# sns.boxplot(x="gender", y="income", data=df, palette="Set2")
sns.boxplot(x=np.where(df['gender'] == 0, "Female", "Male"), y="income", data=df, palette="Set2")
plt.title("Income by Gender (One-Way ANOVA)")
plt.xlabel("Gender")
plt.ylabel("Income")
plt.grid(True)
plt.tight_layout()
plt.show()