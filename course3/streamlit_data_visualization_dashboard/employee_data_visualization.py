import streamlit as st
import pandas as pd

st.title("Data Dashboard")
file = st.file_uploader("Choose a CSV")

if file:
    df = pd.read_csv(file)
    st.write("Data:")
    st.table(df)
    
    column = st.selectbox("Select a column to plot", df.columns[4:8])
    st.write(f"Plotting column: {column}")
    st.line_chart(df[column])