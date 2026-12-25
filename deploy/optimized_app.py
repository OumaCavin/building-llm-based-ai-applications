"""Exercise 3: the slow app, made fast.

The naive version reloads the knowledge base on every interaction. Caching
the data moves the cost to the first run, which is what a Space with a
small CPU allowance needs.
"""

import time

import streamlit as st

st.title("Optimized app")
st.write("The same work, done once instead of on every rerun.")

DATA = [
    "Digital twins model a physical or human subject in software.",
    "Retrieval augmented generation grounds an answer in documents.",
    "Embeddings place related text close together in a vector space.",
    "A tool call lets a model act outside the conversation.",
    "Guardrails screen what goes into and what comes out of a model.",
    "Red teaming probes a system with hostile input before users do.",
]


@st.cache_data(show_spinner="Loading the knowledge base...")
def load_data() -> list:
    """Load the knowledge base once and reuse it on every rerun."""
    time.sleep(0.4)
    return list(DATA)


@st.cache_data(show_spinner="Searching...")
def search(data: list, query: str) -> list:
    """Search the cached knowledge base."""
    terms = [term for term in query.lower().split() if term]
    if not terms:
        return data
    hits = [
        row for row in data
        if any(term in row.lower() for term in terms)
    ]
    return hits or ["No passage matched that query."]


query = st.text_input("Search the knowledge base:")
results = search(load_data(), query)

for row in results:
    st.write("- %s" % row)

st.caption("%d passage(s) loaded." % len(load_data()))
