import re
import time
import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types
@st.cache_data(show_spinner=False)
def cached_answer(question):
    return ask_gemini(question, [])


STARTERS = ["Surprise me with a movie", "Best Tamil movies", "Recommend a comedy", "Recommend a drama"]


def welcome_pick():
    pool = rich[rich["imdb_votes"] > 5000].dropna(subset=["runtime_min", "year", "plot"])
    top = pool.sort_values("imdb_rating", ascending=False).iloc[0]
    hours, rest = divmod(int(top["runtime_min"]), 60)
    first = str(top["plot"]).split(". ")[0].strip().rstrip(".") + "."
    return (f"Welcome to MovieBuzz. Here is a movie to start with. {top['title']}, from {int(top['year'])}, "
            f"rated {top['imdb_rating']} out of 10. It runs {hours} hours and {rest} minutes. {first} "
            "Press a button below for more, or type your own question in the box at the bottom.")


# ---------- The web page ----------
st.set_page_config(page_title="MovieBuzz, a movie chatbot")
st.title("MovieBuzz: a movie chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": welcome_pick()}]

for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.write(m["content"])

cols = st.columns(len(STARTERS))
for col, text in zip(cols, STARTERS):
    if col.button(text):
        st.session_state.pending = text

question = st.chat_input("Ask about a movie") or st.session_state.pop("pending", None)

if question:
    with st.chat_message("user"):
        st.write(question)
    start = time.time()
    try:
        if question in STARTERS:
            answer = cached_answer(question)
        else:
            answer = ask_gemini(question, st.session_state.messages)
    except Exception as e:
        answer = "Sorry, something went wrong. Please try again in a moment."
        print(e)
    with st.chat_message("assistant"):
        st.write(answer)
        st.caption(f"Answered in {time.time() - start:.1f} seconds")
    st.session_state.messages.append({"role": "user", "content": question})
    st.session_state.messages.append({"role": "assistant", "content": answer})