import streamlit as st

st.title("Grade Selector")

grades = ["A", "B", "C", "D", "F"]

selected_grade = st.selectbox(
    "Choose a grade:",
    grades
)

st.write("You selected:", selected_grade)
