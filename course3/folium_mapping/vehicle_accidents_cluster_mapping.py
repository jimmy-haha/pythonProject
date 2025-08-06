import folium
from folium.plugins import MarkerCluster
import pandas as pd
import streamlit as st
from streamlit_folium import st_folium

st.title("Vehicle accidents map")
st.set_page_config(layout='wide')

df = pd.read_csv("accidents.csv", sep=";", encoding='unicode_escape')
m = folium.Map(location=[34, -86], zoom_start=4)
mc = MarkerCluster()

for i, row in df.iterrows():
    lat = row['LATITUDE']
    long = row['LONGITUD']
    folium.CircleMarker(location=[lat, long],
                        tooltip=row['MAN_COLLNAME']
                        ).add_to(mc)

mc.add_to(m)

st_folium(m, width=1400)
