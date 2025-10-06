import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
# Load the Excel file
df = pd.read_csv(os.path.join(os.path.dirname(__file__),'data_sources\\bankloan_cs.csv'))
# print(df.shape)
# print(df.dtypes)
# print(df.describe())
df_filtered = df[df['default'] == 1]
# print(df_filtered.shape)

# Descriptive statistics calculations
mean_price = df_filtered['age'].mean()
median_price = df_filtered['age'].median()
mode_price = df_filtered['age'].mode()[0]
std_dev = df_filtered['age'].std()
range_price = df_filtered['age'].max() - df_filtered['age'].min()
min_price = df_filtered['age'].min()
max_price = df_filtered['age'].max()
print("Descriptive Statistics:")
print(f"Mean: {mean_price}")
print(f"Median: {median_price}")
print(f"Mode: {mode_price}")
print(f"Standard Deviation: {std_dev}")
print(f"Range: {range_price}")
print(f"Minimum: {min_price}")
print(f"Maximum: {max_price}")

# Create histograms, bar chart (by frequency), and pie chart for age
plt.figure(figsize=(12, 8))

# Histogram
plt.subplot(2, 2, 1)
plt.hist(df_filtered['age'], bins=10, edgecolor='black', color='skyblue')
plt.title('Histogram of Age')
plt.xlabel('Age')
plt.ylabel('Frequency')

# Bar chart of price frequencies
plt.subplot(2, 2, 2)
price_counts = df_filtered['age'].value_counts().sort_index()
sns.barplot(x=price_counts.index.astype(str), y=price_counts.values, palette='viridis')
plt.title('Bar Chart of Age')
plt.xlabel('Age')
plt.ylabel('Count')
plt.xticks(rotation=90)

# Pie chart
plt.subplot(2, 2, 3)
top_prices = price_counts.head(5)
plt.pie(top_prices, labels=top_prices.index, autopct='%1.1f%%', startangle=140)
plt.title('Top 5 Frequent Age')
plt.tight_layout()
plt.show()