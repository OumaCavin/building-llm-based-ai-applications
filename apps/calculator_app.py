"""Exercise 1: a calculator built with Streamlit.

Two number inputs, an operation selector and a calculate button, with the
error handling the exercise asks for: dividing by zero is reported rather
than raising.
"""

import streamlit as st

st.title("Calculator")

first = st.number_input("First number", value=0.0)
second = st.number_input("Second number", value=0.0)
operation = st.selectbox("Operation", ["+", "-", "*", "/"])

if st.button("Calculate"):
    if operation == "+":
        result = first + second
    elif operation == "-":
        result = first - second
    elif operation == "*":
        result = first * second
    else:
        if second == 0:
            st.error("Cannot divide by zero.")
            st.stop()
        result = first / second
    st.success("Result: %s" % result)
