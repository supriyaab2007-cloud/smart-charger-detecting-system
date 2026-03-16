from sklearn.linear_model import LinearRegression
import numpy as np

# Example training data
battery_levels = np.array([[20],[40],[60],[80]])
charging_time = np.array([30,60,90,120])

model = LinearRegression()
model.fit(battery_levels, charging_time)

prediction = model.predict([[50]])

print("Predicted charging time:", prediction)