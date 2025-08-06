from faker import Faker
import streamlit as st

faker = Faker()


def generate_names(numbers):
    names = []
    for i in range(numbers):
        names.append(faker.name())
    
    return names


st.title("Random Name Generator")
number_input = st.number_input("Enter the number of names to generate: ", min_value=1, max_value=99, step=1)
button = st.button("Generate Names", type="primary", icon="😁")

if button:
    st.subheader("Generated Names:")
    for name in generate_names(number_input):
        st.write(name)
