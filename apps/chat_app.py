"""Exercise 3: a chat interface with history and timestamps.

The history lives in session state, each message carries a timestamp, and
the sidebar holds the clear button.
"""

from datetime import datetime

import streamlit as st

st.title("Digital Twin Chat")

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("Chat")
    st.metric("Messages", len(st.session_state.messages))
    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])
        st.caption(message["timestamp"].strftime("%H:%M:%S"))

prompt = st.chat_input("Type your message...")
if prompt:
    st.session_state.messages.append(
        {"role": "user", "content": prompt, "timestamp": datetime.now()}
    )
    with st.chat_message("user"):
        st.write(prompt)

    reply = "You said: %s" % prompt
    st.session_state.messages.append(
        {"role": "assistant", "content": reply, "timestamp": datetime.now()}
    )
    with st.chat_message("assistant"):
        st.write(reply)
