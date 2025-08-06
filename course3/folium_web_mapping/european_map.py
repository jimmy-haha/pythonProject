import pandas as pd
import streamlit as st
import folium
from streamlit_folium import st_folium

st.set_page_config(layout='wide')
st.title("European Countries Map")
df = pd.read_csv("europe.csv")

mean_lat = df['Latitude'].mean()
mean_Lon = df['Longitude'].mean()

m = folium.Map(location=[mean_lat, mean_Lon], zoom_start=2)

for i, row in df.iterrows():
    lat = row['Latitude']
    Lon = row['Longitude']
    
    folium.Marker(
        location=[lat, Lon],
        tooltip=row['Country']
    ).add_to(m)

st_folium(m, width=1400)
