import streamlit as st


def convert_to_miles(number):
    return number / 1.6


def convert_to_kilometers(number):
    return number * 1.6


st.title("Kilometers ⇄ Miles Converter")

conversion_type = st.radio("Choose the conversion direction:", ("Kilometers to Miles", "Miles to Kilometers"))
number_input = st.number_input(f"Enter the distance in {conversion_type.split()[0]}:", value=None,
                               placeholder="Type a number...")

button = st.button("Convert")

if button and number_input:
    if conversion_type == "Kilometers to Miles":
        value = convert_to_miles(number_input)
        st.success(f"{number_input} kilometers is equal to {value} miles")
    else:
        value = convert_to_kilometers(number_input)
        st.success(f"{number_input} miles is equal to {value} kilometers")
