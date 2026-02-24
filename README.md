# 🏥 AI Counselor Workload Optimization System
### Predictive Staffing & Smart Case Allocation for Public Helplines

An AI-powered operational system that forecasts call volume, predicts peak crisis hours, and optimizes counselor allocation.

Designed for:
- TELEMANAS
- Crisis Helplines
- University Counseling Centers
- National Mental Health Programs

---

## 🚀 Key Capabilities

### 1️⃣ Call Volume Forecasting
Predicts daily incoming cases using historical data.

### 2️⃣ Peak Hour Detection
Identifies high-risk hours requiring additional staffing.

### 3️⃣ Staffing Recommendation Engine
Recommends optimal number of counselors per shift.

### 4️⃣ Smart Case Allocation
Assigns cases based on:
- Risk level
- Counselor specialization
- Current workload

### 5️⃣ Executive Dashboard
- Call trend analysis
- Peak heatmap
- Counselor utilization
- Risk-weighted load distribution

---

## 🏗 Architecture

Historical Call Logs  
↓  
Volume Prediction Model  
↓  
Workload Engine  
↓  
Allocation Logic  
↓  
Dashboard Insights  

---

## ⚙ Installation

```bash
python -m venv venv
```

Activate:

Windows:
```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🔄 Run System

### Step 1 – Generate Dataset
```bash
python generate_dataset.py
```

### Step 2 – Train Forecast Model
```bash
python train_model.py
```

### Step 3 – Start API
```bash
uvicorn main:app --reload
```

### Step 4 – Launch Dashboard
```bash
streamlit run dashboard.py
```

---

## 📊 Example Output

```json
{
  "predicted_calls": 185,
  "recommended_counselors": 12,
  "allocation_strategy": "Risk-weighted distribution"
}
```

---

## 💼 Deployment Value

- Reduces counselor burnout
- Improves response time
- Ensures high-risk cases prioritized
- Supports government staffing decisions

---

## ⚠ Disclaimer
Prototype for operational modeling purposes only.

---

## 👤 Author
Zohib Khan  
# AI-Counselor-Workload-Optimization
