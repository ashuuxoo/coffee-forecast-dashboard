import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(layout="wide")

st.title("☕ Aficionado Coffee Roasters - Demand Forecast")

# Load data
df = pd.read_csv("forecast_results.csv")
df['ds'] = pd.to_datetime(df['ds'])

# Sidebar
st.sidebar.header("Filters")

start = st.sidebar.date_input("Start Date", df['ds'].min())
end = st.sidebar.date_input("End Date", df['ds'].max())

df = df[(df['ds'] >= pd.to_datetime(start)) & (df['ds'] <= pd.to_datetime(end))]

metric = st.sidebar.selectbox("Select Metric", ["Forecast", "Trend"])

col1, col2 = st.columns(2)

with col1:
    st.subheader("📈 Forecast Line")
    if metric == "Forecast":
        st.line_chart(df.set_index('ds')['yhat'])
    else:
        st.line_chart(df.set_index('ds')['trend'])

with col2:
    st.subheader("📊 Confidence Interval")
    fig, ax = plt.subplots()
    ax.plot(df['ds'], df['yhat'], label='Forecast')
    ax.fill_between(df['ds'], df['yhat_lower'], df['yhat_upper'], alpha=0.3)
    ax.legend()
    st.pyplot(fig)

st.subheader("📌 Key Metrics")

col3, col4, col5 = st.columns(3)

col3.metric("Avg Forecast", round(df['yhat'].mean(), 2))
col4.metric("Max Demand", int(df['yhat'].max()))
col5.metric("Min Demand", int(df['yhat'].min()))

st.subheader("📄 Data Preview")
st.dataframe(df.tail(50))