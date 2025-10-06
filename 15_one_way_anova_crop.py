import pandas as pd
from scipy.stats import f_oneway
import matplotlib.pyplot as plt
import seaborn as sns
import os
os.system("cls")
# Load the dataset
excel_path = os.path.join(os.getcwd(), 'data_sources', 'Crop_Dataset.csv')
df = pd.read_csv(excel_path)

# Group data for ANOVA
grouped_data = [group["yield"].values for i, group in df.groupby("fertilizer")]
# print(grouped_data)
# Perform one-way ANOVA
f_statistic, p_value = f_oneway(*grouped_data)

# Display the ANOVA results
print("F-statistic:", f_statistic)
print("p-value:", p_value)

if p_value < 0.05:
    print("Result: Reject the null hypothesis - significant differences exist among fertilizer types.")
else:
    print("Result: Fail to reject the null hypothesis - no significant difference found among fertilizer types.")
    
# ------------------------------
# Visualization: Box Plot
# ------------------------------
plt.figure(figsize=(8, 6))
sns.boxplot(x="fertilizer", y="yield", data=df, palette="Set2")
plt.title("Crop Yield by Fertilizer Type (One-Way ANOVA)")
plt.xlabel("Fertilizer Type")
plt.ylabel("Crop Yield")
plt.grid(True)
plt.tight_layout()
plt.show()