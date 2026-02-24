from fastapi import FastAPI
from pydantic import BaseModel

from workload_engine import predict_calls, recommend_staff
from allocation_engine import allocate_cases

app = FastAPI(title="Counselor Workload Optimization System")

class ForecastInput(BaseModel):
    day_of_year: int
    high_risk_ratio: float

@app.post("/forecast")
def forecast(data: ForecastInput):
    predicted_calls = predict_calls(data.day_of_year, data.high_risk_ratio)
    recommended = recommend_staff(predicted_calls)
    allocation = allocate_cases(predicted_calls, data.high_risk_ratio)

    return {
        "predicted_calls": predicted_calls,
        "recommended_counselors": recommended,
        "allocation_details": allocation
    }