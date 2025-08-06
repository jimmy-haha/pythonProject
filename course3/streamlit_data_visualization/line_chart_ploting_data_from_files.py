import streamlit as st
import glob

file_names = sorted(glob.glob("files_for_line_chart/*.txt"))

dic = {}
for file_name in file_names:
    with open(file_name) as file:
        key, value = file.read().split(":")
        dic[key] = value

st.title("Numbers from Text Files")
st.line_chart({"keys": dic.keys(), "values": dic.values()}, x="keys", y="values")
st.write("keys and their corresponding values")

for key, value in dic.items():
    st.write(f"{key}: {value}")
