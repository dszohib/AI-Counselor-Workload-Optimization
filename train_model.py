import pandas as pd
import joblib
import os

from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split

os.makedirs("models", exist_ok=True)

df = pd.read_csv("data/call_logs.csv")

X = df[["day_of_year", "high_risk_ratio"]]
y = df["total_calls"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestRegressor()
model.fit(X_train, y_train)

joblib.dump(model, "models/volume_model.pkl")

print("Volume forecasting model trained.")