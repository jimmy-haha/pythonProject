import pandas as pd
import streamlit as st
import folium
from streamlit_folium import st_folium

st.set_page_config(layout='wide')
df = pd.read_csv("earthquakes_yesterday.csv")
mean_lat = df["Latitude"].mean()
mean_log = df["Longitude"].mean()

m = folium.Map(location=[mean_lat, mean_log], zoom_start=2)

for i, row in df.iterrows():
    folium.CircleMarker(
        location=[row['Latitude'], row['Longitude']],
        color="crimson",
        radius=5,
        fill=True,
        fill_color='crimson',
        tooltip=f'location: {row["Location"]}, magnitude: {row["Magnitude"]}'
    ).add_to(m)
    
st_folium(m, width=1400)