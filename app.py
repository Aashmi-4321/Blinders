import re
import time
import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()
MODEL = "gemini-3.5-flash"

# Words we ignore when searching
STOP = set("""a an the of in on at to for and or is are was were what which who
how why when where me my i you tell about give show find some any movie movies
film films best good top recommend suggest with from that this it its be do does
can could would should please like want need""".split())

RULES = """You are MovieBuzz, a movie chatbot for a visually impaired student who uses a screen reader.
Answer ONLY using the movie data provided. If the data does not contain the answer, say so plainly.
Write in plain spoken English for easy understanding. Never use emojis, asterisks, hashtags, bullet symbols, tables or any markdown.
Use short sentences. For lists say First, Second, Third. Say ratings as 8.1 out of 10.
Say runtimes as hours and minutes. Start with the direct answer. Keep replies under 120 words unless asked for more.
End by offering one helpful follow-up question."""


@st.cache_data
def load_data():
    rich = pd.read_csv("movies.csv")
    big = pd.read_csv("imdb_movies_1000_votes.csv")
    rich["search"] = (rich["title"].fillna("") + " " + rich["original_title"].fillna("") + " "
                      + rich["genres"].fillna("") + " " + rich["directors"].fillna("") + " "
                      + rich["language"].fillna("") + " " + rich["plot"].fillna("")).str.lower()
    big["search"] = (big["title"].fillna("") + " " + big["genres"].fillna("") + " "
                     + big["directors"].fillna("")).str.lower()
    return rich, big


rich, big = load_data()


def keywords(question):
    words = re.findall(r"[a-z0-9']+", question.lower())
    return [w for w in words if w not in STOP and len(w) > 2]


def score_rows(df, kws):
    total = 0
    for k in kws:
        total = total + df["search"].str.contains(k, regex=False).astype(int)
    return total


def describe(row, with_plot):
    year = int(row["year"]) if pd.notna(row["year"]) else "unknown"
    mins = int(row["runtime_min"]) if pd.notna(row["runtime_min"]) else "unknown"
    text = (f"Title: {row['title']} ({year}). Genres: {row['genres']}. Director: {row['directors']}. "
            f"IMDb rating: {row['imdb_rating']} from {row['imdb_votes']} votes. Runtime: {mins} minutes.")
    if with_plot:
        text += f" Plot: {str(row['plot'])[:700]}"
    return text


def find_movies(question):
    kws = keywords(question)
    if kws:
        hits = rich.assign(score=score_rows(rich, kws))
        hits = hits[hits["score"] > 0].sort_values(["score", "imdb_votes"], ascending=False).head(5)
        more = big.assign(score=score_rows(big, kws))
        more = more[more["score"] > 0].sort_values(["score", "imdb_votes"], ascending=False).head(8)
        more = more[~more["imdb_id"].isin(hits["imdb_id"])]
    else:
        hits = rich.sort_values("imdb_rating", ascending=False).head(5)
        more = big.head(0)
    if hits.empty:
        hits = rich.sort_values("imdb_rating", ascending=False).head(5)
    lines = ["MOVIES WITH PLOTS:"] + [describe(r, True) for _, r in hits.iterrows()]
    lines += ["OTHER MATCHING MOVIES (no plot):"] + [describe(r, False) for _, r in more.iterrows()]
    return "\n".join(lines)


def ask_gemini(question, history):
    chat = "\n".join(f"{m['role']}: {m['content']}" for m in history[-6:])
    prompt = f"RECENT CHAT:\n{chat}\n\nMOVIE DATA:\n{find_movies(question)}\n\nQUESTION: {question}"
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(system_instruction=RULES),
    )
    return re.sub(r"[*#_`>|]", "", response.text)   # strip symbols screen readers read aloud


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
st.set_page_config(page_title="MovieBuzz: Your Cinema Guide")
st.title("MovieBuzz: Your guide to Movies")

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