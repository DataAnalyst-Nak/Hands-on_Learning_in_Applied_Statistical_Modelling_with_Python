import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.pipeline import Pipeline
import matplotlib.pyplot as plt
import os

# Load dataset
csv_path = os.path.join(os.path.dirname(__file__), 'data_sources', 'House Price Prediction Dataset.csv')
df = pd.read_csv(csv_path)

# Select features and target
X = df[['Area', 'Bedrooms', 'Location']]
y = df['Price']

# Define preprocessing for categorical column
preprocessor = ColumnTransformer(
    transformers=[
        ('location', OneHotEncoder(handle_unknown='ignore'), ['Location'])
    ],
    remainder='passthrough'
)

# Split into training/testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Create pipeline
model = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('regressor', LinearRegression())
])

# Train the model
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Evaluate
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r_squared = r2_score(y_test, y_pred)

# Access the internal linear regression model to get coefficients
regressor = model.named_steps['regressor']
# Feature names after one-hot encoding
encoded_features = model.named_steps['preprocessor'].get_feature_names_out()
print("Feature Coefficients:")
for name, coef in zip(encoded_features, regressor.coef_):
    print(f"{name}: {coef:.2f}")

# Print metrics
print('MSE:', mse)
print('RMSE:', rmse)
print('Intercept:', regressor.intercept_)
print('R-squared:', r_squared)

# Plot actual vs predicted prices
plt.figure(figsize=(8, 5))
plt.scatter(y_test, y_pred, color='blue', alpha=0.6)
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', lw=2)
plt.xlabel('Actual Price')
plt.ylabel('Predicted Price')
plt.title('Actual vs Predicted House Prices')
plt.grid(True)
plt.show()
