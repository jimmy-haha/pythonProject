import streamlit as st
import pandas as pd

st.title("Mars Atmospheric Conditions Dashboard")
file = st.file_uploader("Choose a CSV file")

if file:
    df = pd.read_csv(file)

    column = st.selectbox("Select a column to visualize", df.columns[1:])
    max = df[column].max()
    min = df[column].min()
    min, max = st.slider(f"Select range to filter {column}", min, max, (min, max))
    
    df_filtered = df[df[column].between(min, max)]
    st.line_chart(df_filtered.set_index("Date")[column])