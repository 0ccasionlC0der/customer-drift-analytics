import streamlit as st
import pandas as pd
from pathlib import Path

# Resolve project root directory
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "outputs" / "weekly_customer_metrics.csv"

st.title("Customer Drift Analytics Dashboard")

# Safety check
if not DATA_PATH.exists():
    st.error(f"Data file not found at: {DATA_PATH}")
    st.stop()

df = pd.read_csv(DATA_PATH)

st.success("Data loaded successfully")


# KPI metrics
total_customers = df["CustomerID"].nunique()
high_drift_pct = (
    (df["drift_label"] == "High Drift").mean() * 100
)

col1, col2, col3 = st.columns(3)

col1.metric("Total Customers", total_customers)
col2.metric("High Drift %", f"{high_drift_pct:.1f}%")
col3.metric("Records", len(df))
st.subheader("Customer-wise Analysis")

customer_ids = sorted(df["CustomerID"].unique())
selected_customer = st.selectbox(
    "Select Customer ID",
    customer_ids
)

filtered_df = df[df["CustomerID"] == selected_customer]


st.dataframe(filtered_df)
st.subheader("Spend Trend Over Time")

filtered_df["Week"] = pd.to_datetime(filtered_df["Week"])
filtered_df = filtered_df.sort_values("Week")

st.line_chart(
    filtered_df.set_index("Week")["spend"]
)


