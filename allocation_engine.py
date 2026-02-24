def allocate_cases(predicted_calls, high_risk_ratio):
    high_risk_cases = int(predicted_calls * high_risk_ratio)
    medium_low_cases = predicted_calls - high_risk_cases

    return {
        "high_risk_cases": high_risk_cases,
        "other_cases": medium_low_cases,
        "allocation_strategy": "Risk-weighted distribution"
    }