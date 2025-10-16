# //writefile app.py
import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Predictive Maintenance Dashboard (FD002)")
df = pd.read_csv("val_predictions.csv")

selected_unit = st.selectbox("Select Engine Unit:", sorted(df['unit'].unique()))
sub = df[df['unit'] == selected_unit]

fig1 = px.line(sub, x='cycle', y=['RUL', 'RUL_Pred'], title=f'RUL Prediction for Unit {selected_unit}')
st.plotly_chart(fig1)

fig2 = px.line(sub, x='cycle', y='Fail_Prob', title='Failure Probability Over Time')
st.plotly_chart(fig2)

st.dataframe(sub[['cycle', 'RUL', 'RUL_Pred', 'Fail_Prob']].tail(10))
