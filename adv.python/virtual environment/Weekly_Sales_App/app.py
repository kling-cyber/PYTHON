import streamlit as st
import statistics
import pandas as pd
import openpyxl
import plotly.express as px
df = pd.read_excel("sales.xlsx")
st.title("Weekly Sales App")
st.write("Best accurate result")
st.header("WEEKLY SALES DATA")
#calculate all mathematical operations
st.metric(label="Total Weekly Units Sold", value=df['Units'].sum())
st.metric(label="Max Weekly Sales", value=df['Units'].max())
st.metric(label="Min Weekly Sales", value=df['Units'].min())
st.metric(label="Average Weekly Sales", value=df['Units'].mean())
st.metric(label="Mode Weekly Sales", value=statistics.mode(df['Units']))
st.header("WEEKLY SALES DATA VISUALIZATION")
st.write("This is a Table of Weekly Sales Data")
st.table(df)
st.write("This is a Pie Chart of Weekly Sales Data")
fig = px.pie(df, title='Weekly Sales Data', names='Day', values='Units', hole=0.01)
st.plotly_chart(fig)