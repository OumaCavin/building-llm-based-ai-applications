"""Exercise 4: a metrics dashboard.

Three metric columns, tabbed views, an expander for details and a sidebar
with the filters, which is the layout the exercise asks for.
"""

import streamlit as st

st.set_page_config(page_title="Twin Dashboard", layout="wide")
st.title("Twin Dashboard")

with st.sidebar:
    st.header("Filters")
    period = st.selectbox("Period", ["Today", "Week", "Month"])
    activity = st.selectbox("Activity", ["All", "Run", "Work", "Exercise", "Leisure"])
    show_details = st.checkbox("Show details", value=True)

col1, col2, col3 = st.columns(3)
col1.metric("Sessions", 128, "+12%")
col2.metric("Tool calls", 431, "+8%")
col3.metric("Answer quality", "94%", "+2%")

tab1, tab2, tab3 = st.tabs(["Overview", "Activity", "Notes"])

with tab1:
    st.write("Showing the %s view for %s activity." % (period.lower(), activity.lower()))

with tab2:
    st.bar_chart({"Sessions": [12, 19, 3, 22, 17, 31, 24]})

with tab3:
    st.table({"Day": ["Mon", "Tue", "Wed"], "Steps": [8200, 11000, 6400]})

if show_details:
    with st.expander("Details"):
        st.write("The twin answered 431 questions and called 12 tools this week.")
