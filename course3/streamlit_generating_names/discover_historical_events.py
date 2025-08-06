import requests
import streamlit as st

st.title("Historical Events Viewer")
st.write("Enter a date to retrieve historical events.")
month = st.number_input("Enter the month(e.g., 7 for July):", min_value=1, max_value=12, step=1)

day = st.number_input("Enter the day(e.g., 1 for the 1st):", min_value=1, max_value=31, step=1)

button = st.button("Show Events", type="primary")

if button:
    response = requests.get(f"https://history.muffinlabs.com/date/{month}/{day}")
    json = response.json()
    # st.json(json)
    for event in json['data']['Events']:
        st.subheader(f"Historical Events on {month}/{day}")
        st.write(f"Year: {event['year']}")
        st.write(f"Description: {event['text']}")
        st.write(f"Link: {event['links'][0].get('link')}")
        st.divider()
