import requests
import streamlit as st


def convert(from_currency, to_currency, value):
    response = requests.get(f"https://v6.exchangerate-api.com/v6/1237866475591173ebfa7c82/latest/{from_currency}")
    json = response.json()
    print(json)
    
    return json['conversion_rates'][to_currency] * value


st.title("Currency Converter: USD ⇌ EUR")

checked = st.radio("Currency Conversion", ["USD TO EUR", "EUR TO USD"])
amount = st.number_input("Input amount")

button = st.button("convert")

if "USD" == checked[:3]:
    if button:
        euro = convert("USD", "EUR", amount)
        st.success(f"{amount} {checked[:3]} is equal to {euro:.2f} {checked[-3:]}")
else:
    if button:
        usd = convert("EUR", "USD", amount)
        st.success(f"{amount} {checked[:3]} is equal to {usd:.2f} {checked[-3:]}")
