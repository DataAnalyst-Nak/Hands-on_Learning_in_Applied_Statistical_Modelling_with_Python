import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
# Load the Excel file
df = pd.read_excel(os.path.join(os.path.dirname(__file__),'data_sources\ABC_Stock_Price.xlsx'))
# Clean the dataset: drop the first row with all NaN values
df_cleaned = df.dropna(subset=['Closing_Price']).reset_index(drop=True)
# Convert date column to datetime
df_cleaned['Date'] = pd.to_datetime(df_cleaned['Date'], dayfirst=True)
# Descriptive statistics calculations
mean_price = df_cleaned['Closing_Price'].mean()
median_price = df_cleaned['Closing_Price'].median()
mode_price = df_cleaned['Closing_Price'].mode()[0]
std_dev = df_cleaned['Closing_Price'].std()
range_price = df_cleaned['Closing_Price'].max() - df_cleaned['Closing_Price'].min()
min_price = df_cleaned['Closing_Price'].min()
max_price = df_cleaned['Closing_Price'].max()
print("Descriptive Statistics:")
print(f"Mean: {mean_price}")
print(f"Median: {median_price}")
print(f"Mode: {mode_price}")
print(f"Standard Deviation: {std_dev}")
print(f"Range: {range_price}")
print(f"Minimum: {min_price}")
print(f"Maximum: {max_price}")
# Create histograms, bar chart (by frequency), and pie chart for Closing_Price
plt.figure(figsize=(12, 8))
# Histogram
plt.subplot(2, 2, 1)
plt.hist(df_cleaned['Closing_Price'], bins=10, edgecolor='black', color='skyblue')
plt.title('Histogram of Closing Prices')
plt.xlabel('Price')
plt.ylabel('Frequency')
# Bar chart of price frequencies
plt.subplot(2, 2, 2)
price_counts = df_cleaned['Closing_Price'].value_counts().sort_index()
sns.barplot(x=price_counts.index.astype(str), y=price_counts.values, palette='viridis')
plt.title('Bar Chart of Closing Prices')
plt.xlabel('Price')
plt.ylabel('Count')
plt.xticks(rotation=90)
# Pie chart
plt.subplot(2, 2, 3)
top_prices = price_counts.head(5)
plt.pie(top_prices, labels=top_prices.index, autopct='%1.1f%%', startangle=140)
plt.title('Top 5 Frequent Closing Prices')
plt.tight_layout()
plt.show()