import streamlit as st
import os

file_names = sorted(os.listdir("files_for_plot_chart"))

y_values = []
for file_name in file_names:
    with open(f"files_for_plot_chart/{file_name}") as file:
        y_values.append(float(file.read()))

x_names = [file_name[0] for file_name in file_names]

st.title("Numbers from Text Files")
st.line_chart({"x_names": x_names, "y_values": y_values}, x="x_names", y="y_values")
# st.write("keys and their corresponding values")
#
# for key, value in dic.items():
#     st.write(f"{key}: {value}")
