import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
from sklearn.metrics import mean_absolute_error, mean_squared_error
import warnings
warnings.filterwarnings('ignore')


# Step 1: Prepare historical sales data
data = {
'Month': [
'2023-01', '2023-02', '2023-03', '2023-04', '2023-05', '2023-06',
'2023-07', '2023-08', '2023-09', '2023-10', '2023-11', '2023-12'
],
'Sales': [240, 255, 270, 300, 280, 310, 295, 320, 330, 340, 360, 375]
}
df = pd.DataFrame(data)
df['Month'] = pd.to_datetime(df['Month'])
df.set_index('Month', inplace=True)
# Step 2: Fit ARIMA(1,1,1) model
model = ARIMA(df['Sales'], order=(1, 1, 1))
model_fit = model.fit()
# Step 3: Forecast next 12 months
forecast = model_fit.forecast(steps=12)
future_dates = pd.date_range(start='2024-01-01', periods=12, freq='MS')
# Step 4: Evaluate model (on training data)
fitted_values = model_fit.fittedvalues
# Align the actual and predicted series (exclude first NaN)
actual = df['Sales'][1:].copy()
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
# Step 6: Plot historical and forecasted sales
plt.figure(figsize=(10, 5))
plt.plot(df.index, df['Sales'], label='Historical Sales', marker='o')
plt.plot(future_dates, forecast, label='Forecasted Sales (2024)', marker='o', linestyle='--')
plt.title('Sales Forecast Jan-Dec 2024')
plt.xlabel('Date')
plt.ylabel('Sales (units)')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()