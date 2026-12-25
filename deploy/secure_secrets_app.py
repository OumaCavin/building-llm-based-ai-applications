"""Exercise 2: an app that handles API keys safely.

Secrets are read from the environment, which is how a Hugging Face Space
supplies them. The key is never printed, never written to disk and never
sent to the browser. If no key is configured, the app says so and offers a
fallback, so the app still works for anyone who clones the repository.
"""

import os

import streamlit as st

st.title("Secure secrets")
st.write("This app shows how to use an API key without leaking it.")

# The name of the secret, not the secret itself.
SECRET_NAME = "GROQ_API_KEY"


def read_secret(name: str) -> str:
    """Read a secret from the environment, or return an empty string.

    On a Hugging Face Space the secret is an environment variable. Locally it
    can come from a .env file that is never committed.
    """
    value = os.getenv(name, "")
    if not value:
        try:
            from dotenv import load_dotenv

            load_dotenv()
            value = os.getenv(name, "")
        except ImportError:
            value = ""
    return value.strip()


def masked(value: str) -> str:
    """Show only the last four characters, so a key can be recognised."""
    if not value:
        return "not set"
    if len(value) <= 4:
        return "*" * len(value)
    return "*" * (len(value) - 4) + value[-4:]


api_key = read_secret(SECRET_NAME)

if api_key:
    st.success("A %s is configured (ending in %s)." % (SECRET_NAME, masked(api_key)))
else:
    st.warning(
        "No %s is configured, so the app is running in offline mode." % SECRET_NAME
    )
    st.info(
        "Add the secret in the Space settings, or export %s in your shell "
        "before starting the app." % SECRET_NAME
    )

name = st.text_input("Your name:")
if name:
    st.success("Hello, %s!" % name)
