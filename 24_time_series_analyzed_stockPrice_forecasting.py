import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
from datetime import datetime
from sklearn.metrics import mean_absolute_error, mean_squared_error
import warnings
warnings.filterwarnings('ignore')

# Step 1: Prepare historical Closing Price data
excel_path = os.path.join(os.getcwd(), 'data_sources', 'ABC_StockPrice_Jan-Jun2025.xlsx')
df = pd.read_excel(excel_path)
df['Date'] = pd.to_datetime(df['Date']).dt.to_period('M').dt.to_timestamp() # trunc date to month
df2 = df[df['Date'] >= datetime(2025,6,1)]
df = df[df['Date'] < datetime(2025,7,1)]
df = df.groupby('Date')['Closing Price'].sum().reset_index()
df2 = df2.groupby('Date')['Closing Price'].sum().reset_index()
# print(df.head(10))
df.set_index('Date', inplace=True)
# Step 2: Fit ARIMA(1,1,1) model
model = ARIMA(df['Closing Price'], order=(1, 1, 1))
model_fit = model.fit()
# Step 3: Forecast next 12 months
forecast = model_fit.forecast(steps=6)
future_dates = pd.date_range(start='2025-07-01', periods=6, freq='MS')
# Step 4: Evaluate model (on training data)
fitted_values = model_fit.fittedvalues
# Align the actual and predicted series (exclude first NaN)
actual = df['Closing Price'][1:].copy()
predicted = fitted_values[1:]
actual = actual[:len(predicted)]
predicted = predicted[:len(actual)]
# Calculate evaluation metrics
mae = mean_absolute_error(actual, predicted)
rmse = np.sqrt(mean_squared_error(actual, predicted))
mape = np.mean(np.abs((actual - predicted) / actual)) * 100
# MAPE interpretation
if mape < 10:
    interpretation = "Excellent"
elif mape < 20:
    interpretation = "Good"
elif mape < 50:
    interpretation = "Acceptable"
else:
    interpretation = "Poor"

# Step 5: Print evaluation results
print("\nModel Evaluation Metrics:")
print(f"MAE (Mean Absolute Error) : {mae:.2f}")
print(f"RMSE (Root Mean Squared Error) : {rmse:.2f}")
print(f"MAPE (Mean Absolute Percentage) : {mape:.2f}% → {interpretation}")

# Step 6: Plot historical and forecasted Closing Price
plt.figure(figsize=(10, 5))
plt.plot(df.index, df['Closing Price'], label='Historical Closing Price (Jan-June 2025)', marker='o')
plt.plot(future_dates, forecast, label='Forecasted Closing Price (July-Dec 2025)', marker='o', linestyle='--')
plt.plot(df2['Date'], df2['Closing Price'], label='Acual Closing Price (July-Dec 2025)', marker='o', linestyle='-')

plt.title('Closing Price Forecast July-Dec 2025')
plt.xlabel('Date')
plt.ylabel('Closing Price (units)')
plt.ylim(0)
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()