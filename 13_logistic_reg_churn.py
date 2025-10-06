import os
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
from matplotlib.colors import LinearSegmentedColormap
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

os.system("cls")
# Step 1: Load the dataset
excel_path = os.path.join(os.getcwd(), 'data_sources', 'Customer_Churn_Dataset.xlsx')
df = pd.read_excel(excel_path)

# Step 2: Convert TotalCharges safely to numeric (coerce errors to NaN)
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')

# Optional: Handle missing TotalCharges (fill with 0 or drop rows)
df['TotalCharges'] = df['TotalCharges'].fillna(0)

# Step 3: Encode categorical columns using LabelEncoder
cat_cols = df.select_dtypes(include=['object', 'category']).columns
encoders = {}  # dict to store encoders

for col in cat_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    encoders[col] = le  # save encoder for this column
    
# Step 4: Select numeric columns for correlation calculation
numerical_df = df.select_dtypes(include=np.number)

# Step 5: Calculate correlation of all features with target 'Churn' (replace with your target)
target_corr = numerical_df.corr()['Churn']

# Step 6: Select features positively correlated with target (exclude target itself)
positive_corr_features = target_corr[target_corr >= 0.1].drop('Churn').index.tolist()

# Include target in the selected dataframe for heatmap
df_selected = df[positive_corr_features + ['Churn']]

# Step 7: Compute correlation matrix of selected features
cr = df_selected.corr(method='pearson')

# Step 8: Create custom colormap
custom_cmap = LinearSegmentedColormap.from_list("custom_blue", ["white", "#005b7e"])

# Step 9: Plot heatmap
plt.figure(figsize=(6, 6))
sns.heatmap(cr[['Churn']], annot=True, fmt=".2f", cmap=custom_cmap)
plt.title("Heatmap of Features Positively Correlated with Churn")
plt.show()

X = df[positive_corr_features]
y = df['Churn']

# Step 3: Split into train and test sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2,random_state=42)

# Step 4: Create and train the logistic regression model
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# Step 5: Make predictions
y_pred = model.predict(X_test)

# Step 6: Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
conf_matrix = confusion_matrix(y_true=y_test, y_pred=y_pred)
report = classification_report(y_test, y_pred)
print()
print(f'Accuracy: {accuracy:.2f}')
print()
print('Confusion Matrix:\n', conf_matrix)
print()
print('Classification Report:\n', report)
print()

X_test['True Label'] = y_test
X_test['Predicted Label'] = y_pred
# print(X_test.head())

## revert numeric codes back to original strings.
for col, le in encoders.items():
    if 'Churn' in col:
        X_test['True Label'] = encoders['Churn'].inverse_transform(y_test)
        X_test['Predicted Label'] = encoders['Churn'].inverse_transform(y_pred)
    if col in X_test.columns:
        X_test[col] = le.inverse_transform(X_test[col])

## include all info. from original df
df = pd.read_excel(excel_path)
df = df.loc[X_test.index]  # select same rows as test set
df['Actual Label'] =  X_test['True Label'].values
df['Predicted Label'] =  X_test['Predicted Label'].values
df.to_csv('testset_customer_churn_predicted.csv')
print("Show 5 rows:\n", df.head())
