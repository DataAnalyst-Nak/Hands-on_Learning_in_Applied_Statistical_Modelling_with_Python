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
excel_path = os.path.join(os.getcwd(), 'data_sources', 'Crop_Dataset.csv')
df = pd.read_csv(excel_path)

# Rename 'yield' column to avoid Python keyword conflict
df = df.rename(columns={"yield": "Yield"})

# ------------------------------
# Fit the Two-Way ANOVA model
# ------------------------------
model = ols('Yield ~ fertilizer + density + fertilizer:density', data=df).fit()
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
    if effect in ['fertilizer:density','Residual']: continue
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
sns.boxplot(data=df, x='density', y='Yield', hue='fertilizer', dodge=True)
plt.title("Fertilizer and Density on Crop Yield")
plt.xlabel("Density")
plt.ylabel("Crop Yield")
plt.grid(True)
plt.tight_layout()
plt.show()
