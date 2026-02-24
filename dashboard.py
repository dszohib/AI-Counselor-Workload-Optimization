import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Counselor Workload Dashboard")

df = pd.read_csv("data/call_logs.csv")

st.metric("Total Days Recorded", len(df))
st.metric("Average Daily Calls", int(df["total_calls"].mean()))

st.subheader("Call Volume Trend")

plt.figure()
plt.plot(df["day_of_year"], df["total_calls"])
st.pyplot(plt)

st.subheader("High Risk Ratio Distribution")
st.bar_chart(df["high_risk_ratio"])