"""Exercise 1: the smallest app that deploys cleanly.

Run it locally with:

    streamlit run deploy/hello_world_app.py
"""

import streamlit as st

st.title("Hello, World!")
st.write("My first deployed Streamlit app!")

name = st.text_input("Your name:")
if name:
    st.success("Hello, %s!" % name)
