import streamlit as st
from conversion import convert_excel_to_json

st.title("Excel to Json Converter")
st.write("Upload an Excel file to convert it to JSON format")
uploaded_file = st.file_uploader("Choose an Excel file", type=["xlsx", "xls"])
print(uploaded_file)
print(type(uploaded_file))

if uploaded_file:
    json_data = convert_excel_to_json(uploaded_file)
    st.json(json_data)
    
    st.download_button(label="Download JONS"
                       , data=json_data
                       , file_name="converted.json"
                       , mime="application/json")
                    


