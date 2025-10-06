import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
import matplotlib.pyplot as plt
import os

# Load dataset
df = pd.read_excel(os.path.join(os.path.dirname(__file__),'data_sources\\Hospital_Dataset.xlsx'))
# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(df['Age'], df['Number of Days Admitted'], test_size=0.20, random_state=42)
# Create a linear regression model
model = LinearRegression()
# Fit the model to the training data
model.fit(X_train.values.reshape(-1, 1), y_train.values)
# Make predictions on the test set
y_pred = model.predict(X_test.values.reshape(-1, 1))
# Calculate the mean squared error (MSE)
mse = mean_squared_error(y_test, y_pred)
# Calculate the root mean squared error (RMSE)
rmse = np.sqrt(mse)
# Calculate the R-squared value
r_squared = r2_score(y_test, y_pred)
# Print the MSE, RMSE, slope, intercept, and R-squared value
print('MSE:', mse)
print('Slope:', model.coef_)
print('Y-intercept:', model.intercept_)
print('R-squared:', r_squared)
# Plot the predicted calories burned against the actual calories burned
plt.scatter(X_test, y_test, color='blue', label='Actual Number of Days Admitted')
plt.plot(X_test, y_pred, color='red', label='Predicted Number of Days Admitted')
plt.xlabel('Age')
plt.ylabel('Number of Days Admitted')
plt.legend()
plt.show()