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
# Load the dataset
excel_path = os.path.join(os.getcwd(), 'data_sources', 'insurance_claims.xlsx')
df = pd.read_excel(excel_path)

# Encode categorical columns using LabelEncoder
cate_cols = ['claim_type','uninhabitable']
selected_cols = ['claim_amount','coverage','deductible','income'] + cate_cols
cat_cols = df[cate_cols]
encoders = {}  # dict to store encoders

for col in cat_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    encoders[col] = le  # save encoder for this column
    
X = df[selected_cols]
y = df['fraudulent']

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
report = classification_report(y_test, y_pred, zero_division=0)
print()
print("Fraudulent value counts:\n", y.value_counts())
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
    if 'fraudulent' in col:
        X_test['True Label'] = encoders['fraudulent'].inverse_transform(y_test)
        X_test['Predicted Label'] = encoders['fraudulent'].inverse_transform(y_pred)
    if col in X_test.columns:
        X_test[col] = le.inverse_transform(X_test[col])

## include all info. from original df
df = pd.read_excel(excel_path)
df = df.loc[X_test.index]  # select same rows as test set
df['Actual Label'] =  X_test['True Label'].values
df['Predicted Label'] =  X_test['Predicted Label'].values
df.to_csv('testset_fraudulent_predicted.csv')
print("Show 5 rows:\n", df.head())
