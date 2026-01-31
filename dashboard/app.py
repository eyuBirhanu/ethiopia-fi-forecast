import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import os

st.set_page_config(page_title="Ethiopia FI Forecast", layout="wide")

# --- Header ---
st.title("🇪🇹 National Financial Inclusion Forecast (2025-2027)")
st.markdown("""
**Business Objective:** Forecast Ethiopia's progress on Access (Account Ownership) and Usage (Digital Payments).
""")

# --- Load Data ---
@st.cache_data
def load_data():
    hist = pd.read_csv('data/processed/enriched_data.csv')
    fore = pd.read_csv('data/processed/forecast_results.csv')
    return hist, fore

try:
    df_hist, df_fore = load_data()
except Exception as e:
    st.error(f"Data not found. Please run Notebooks 1-4 first. Error: {e}")
    st.stop()

# --- Sidebar Controls ---
st.sidebar.header("Scenario Planning")
scenario = st.sidebar.radio("Select Economic Scenario:", ["Base", "Optimistic", "Pessimistic"])

# --- Main Metrics ---
last_hist = df_hist[df_hist['indicator_code']=='ACC_OWNERSHIP'].sort_values('observation_date').iloc[-1]['value_numeric']
pred_2027 = df_fore[(df_fore['year']==2027) & (df_fore['scenario']==scenario)]['value'].values[0]
growth = pred_2027 - last_hist

col1, col2, col3 = st.columns(3)
col1.metric("Current Ownership (2024)", f"{last_hist}%")
col2.metric(f"2027 Forecast ({scenario})", f"{pred_2027}%", f"{growth:+.1f}pp")
col3.metric("Target (NFIS-II)", "60%", f"{pred_2027-60:+.1f}pp")

# --- The "Pro" Chart with Uncertainty Bands ---
st.subheader("Account Ownership Trajectory")

fig = go.Figure()

# 1. Historical Line
hist_data = df_hist[df_hist['indicator_code']=='ACC_OWNERSHIP'].sort_values('observation_date')
fig.add_trace(go.Scatter(
    x=hist_data['observation_date'], 
    y=hist_data['value_numeric'],
    mode='lines+markers',
    name='Historical (Findex)',
    line=dict(color='black', width=3)
))

# 2. Forecast Line
fore_data = df_fore[df_fore['scenario'] == scenario]
# Create date column for plotting
fore_data['date'] = pd.to_datetime(fore_data['year'].astype(str) + '-12-31')

# Add Confidence Interval (Shaded Area)
fig.add_trace(go.Scatter(
    x=pd.concat([fore_data['date'], fore_data['date'][::-1]]),
    y=pd.concat([fore_data['upper_bound'], fore_data['lower_bound'][::-1]]),
    fill='toself',
    fillcolor='rgba(0,100,80,0.2)',
    line=dict(color='rgba(255,255,255,0)'),
    hoverinfo="skip",
    name='Uncertainty Range'
))

# Add Forecast Line
fig.add_trace(go.Scatter(
    x=fore_data['date'], 
    y=fore_data['value'],
    mode='lines+markers',
    name=f'Forecast ({scenario})',
    line=dict(color='blue', dash='dash')
))

fig.update_layout(height=500, template="plotly_white")
st.plotly_chart(fig, use_container_width=True)

# --- Data Table ---
with st.expander("View Underlying Forecast Data"):
    st.table(fore_data[['year', 'scenario', 'value', 'lower_bound', 'upper_bound', 'description']])