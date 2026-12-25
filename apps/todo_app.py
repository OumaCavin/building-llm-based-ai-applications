"""Exercise 2: a todo list that survives a rerun.

Streamlit reruns the whole script on every interaction, so plain variables
do not keep their value. Session state is what makes the list persistent.
"""

import streamlit as st

st.title("Todo List")

if "todos" not in st.session_state:
    st.session_state.todos = []

new_todo = st.text_input("What needs doing?")
add_clicked = st.button("Add")
if add_clicked and new_todo.strip():
    st.session_state.todos.append(new_todo.strip())
    st.rerun()

if st.button("Clear all"):
    st.session_state.todos = []
    st.rerun()

if not st.session_state.todos:
    st.info("Nothing on the list yet.")
else:
    for index, todo in enumerate(st.session_state.todos):
        st.write("%d. %s" % (index + 1, todo))
    st.caption("%d item(s) on the list." % len(st.session_state.todos))
