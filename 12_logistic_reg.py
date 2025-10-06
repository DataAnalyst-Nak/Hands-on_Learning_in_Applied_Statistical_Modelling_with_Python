import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix,classification_report
import os

# Step 1: Load the dataset
csv_path = os.path.join(os.path.dirname(__file__), 'data_sources', 'bankloan_cs.csv')
df = pd.read_csv(csv_path)

# Check available columns
print("Available columns:\n", df.columns)
print()
print("Sample Data:\n", df)
print()

# Step 2: Select features and target
# Adjust feature names below based on the actual column names printed above
# Example: assume 'default' is the target, and you use available features
feature_columns = ['age', 'income'] # update with real, existing columns
X = df[feature_columns]
y = df['default'] # ensure this matches the target column name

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
print(f'Accuracy: {accuracy:.2f}')
print()
print('Confusion Matrix:\n', conf_matrix)
print()
print('Classification Report:\n', report)
print()

X_test['True Label'] = y_test
X_test['Predicted Label'] = y_pred
print("Show 5 rows:\n", X_test.head())
