import pandas as pd
import random
import os

os.makedirs("data", exist_ok=True)

data = []

for day in range(1, 366):
    base_calls = random.randint(80, 150)

    # Simulate seasonal spikes
    if day in range(90, 120) or day in range(300, 330):
        base_calls += random.randint(30, 60)

    high_risk_ratio = random.uniform(0.1, 0.3)

    data.append([
        day,
        base_calls,
        round(high_risk_ratio, 2)
    ])

df = pd.DataFrame(data, columns=[
    "day_of_year",
    "total_calls",
    "high_risk_ratio"
])

df.to_csv("data/call_logs.csv", index=False)

print("Call log dataset generated.")