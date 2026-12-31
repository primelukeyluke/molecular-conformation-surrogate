from sklearn.model_selection import train_test_split
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
df = pd.read_csv("butane_data.csv")
df["cos1"] = np.cos(np.radians(df["Angle"]))
df["cos3"] = np.cos(3 * np.radians(df["Angle"]))
train, test = train_test_split(df, test_size=0.2, random_state=42)
tables = (len(train), len(test))
print(tables)
model = LinearRegression() #energy = c₀ + c₁·cos(x) + c₂·cos(3x)
model.fit(train[["cos1", "cos3"]], train["Energy"])
guesses = model.predict(test[["cos1", "cos3"]])
print(mean_absolute_error(test["Energy"], guesses))
print(model.intercept_)
print(model.coef_)
import matplotlib.pyplot as plt
plt.scatter(df["Angle"], df["Energy"], label="Actual Data")
plt.plot(df["Angle"], model.predict(df[["cos1", "cos3"]]), color="red", label="Model Prediction")
plt.title("Butane Energy Model Performance")
plt.xlabel("Angle (degrees)")
plt.ylabel("Relative Energy (kcal/mol)")
plt.legend()
plt.show()