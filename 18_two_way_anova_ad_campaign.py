import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import statsmodels.api as sm
from statsmodels.formula.api import ols

# Clear terminal (optional on Windows)
os.system("cls" if os.name == "nt" else "clear")

# ------------------------------
# Load the dataset
# ------------------------------
excel_path = os.path.join(os.getcwd(), 'data_sources', 'Ad-Campaign_Dataset.csv')
df = pd.read_csv(excel_path)

# Rename 'yield' column to avoid Python keyword conflict
df = df.rename(columns={"Sales (in thousands)": "Sales"})

# ------------------------------
# Fit the Two-Way ANOVA model
# ------------------------------
model = ols('Sales ~ Platform + Design + Platform:Design', data=df).fit()
anova_table = sm.stats.anova_lm(model, typ=2)

# ------------------------------
# Display the ANOVA table
# ------------------------------
# print("========== Two-Way ANOVA Table ==========")
# print(anova_table)

# ------------------------------
# Interpret p-values
# ------------------------------
print("\n========== Hypothesis Testing Results ==========")
for effect in anova_table.index:
    f_stats = anova_table.loc[effect, "F"]
    p_value = anova_table.loc[effect, "PR(>F)"]
    if effect in ['Platform:Design','Residual']: continue
    print("F-statistic:", f_stats)
    print("p-value:", p_value)
    if p_value < 0.05:
        print(f"Result: Reject the null hypothesis - significant effect exist among {effect} types.")
    else:
        print(f"Result: Fail to reject the null hypothesis - no significant difference found among {effect} types.")
    print(f"-"*50)

# ------------------------------
# Visualization: Interaction Plot
# ------------------------------
plt.figure(figsize=(7, 5))
sns.boxplot(data=df, x='Platform', y='Sales', hue='Design', dodge=True)
plt.title("Platform and Design on Sales")
plt.xlabel("Platform")
plt.ylabel("Sales (in thousands)")
plt.grid(True)
plt.tight_layout()
plt.show()
