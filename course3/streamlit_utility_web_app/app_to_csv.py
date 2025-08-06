import streamlit as st
from conversion import convert_excel_to_csv

st.title("Excel to CSV Converter")
st.write("Upload an Excel file to convert it to CSV format")
uploaded_file = st.file_uploader("Choose an Excel file", type=["xlsx", "xls"])

if uploaded_file:
    csv_data = convert_excel_to_csv(uploaded_file)
    # st.text(csv_data)

    st.text_area(label="Preview", value=csv_data, height=None, max_chars=None, key=None, help=None, on_change=None,
                 args=None, kwargs=None, placeholder=None, disabled=False, label_visibility="visible", width="stretch")
    
    st.download_button(label="Download csv",
                       data=csv_data,
                       file_name="converted_csv.csv",
                       mime="text/plain")
