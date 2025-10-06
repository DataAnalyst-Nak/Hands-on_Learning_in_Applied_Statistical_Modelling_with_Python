import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
# Load the Excel file
df = pd.read_csv(os.path.join(os.path.dirname(__file__),'data_sources\\demo.csv'))
# print(df.shape)
# print(df.isnull().sum())
# print(df.dtypes)
# print(df.describe())
# print(df.income.nunique())
# df = df[df['default'] == 1]
# # print(df.shape)
# df = df


# Descriptive statistics calculations
mean_price = df['income'].mean()
median_price = df['income'].median()
mode_price = df['income'].mode()[0]
std_dev = df['income'].std()
range_price = df['income'].max() - df['income'].min()
min_price = df['income'].min()
max_price = df['income'].max()
print("Descriptive Statistics:")
print(f"Mean: {mean_price}")
print(f"Median: {median_price}")
print(f"Mode: {mode_price}")
print(f"Standard Deviation: {std_dev}")
print(f"Range: {range_price}")
print(f"Minimum: {min_price}")
print(f"Maximum: {max_price}")

# Create histograms, bar chart (by frequency), and pie chart for income
plt.figure(figsize=(12, 8))

# Histogram
plt.subplot(2, 2, 1)
plt.hist(df['income'], bins=10, edgecolor='black', color='skyblue')
plt.title('Histogram of income')
plt.xlabel('income')
plt.ylabel('Frequency')

# Bar chart of price frequencies
plt.subplot(2, 2, 2)
price_counts = df['age'].value_counts().sort_index()
sns.barplot(x=price_counts.index.astype(str), y=price_counts.values, palette='viridis')
plt.title('Bar Chart of age')
plt.xlabel('age')
plt.ylabel('Count')
plt.xticks(rotation=90)

# Pie chart
plt.subplot(2, 2, 3)
top_prices = price_counts.head(5)
plt.pie(top_prices, labels=top_prices.index, autopct='%1.1f%%', startangle=140)
plt.title('Top 5 Frequent age')
plt.tight_layout()
plt.show()