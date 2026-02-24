import joblib

model = joblib.load("models/volume_model.pkl")

def predict_calls(day_of_year, high_risk_ratio):
    prediction = model.predict([[day_of_year, high_risk_ratio]])[0]
    return int(prediction)

def recommend_staff(predicted_calls):
    # Assume one counselor handles 15 cases/day
    return max(1, predicted_calls // 15)