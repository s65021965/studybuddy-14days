from pathlib import Path

import streamlit as st
from langchain_core.messages import AIMessage, HumanMessage

from studybuddy.chains import explain_chain, make_flashcards, summarise_chain
from studybuddy.chat import PERSONA, chat
from studybuddy.loaders import load_all

DATA_DIR = Path(__file__).resolve().parent / "data"
KEEP_LAST = 10  # messages sent along with the persona

st.set_page_config(page_title="StudyBuddy", page_icon="📚")
st.title("📚 StudyBuddy")

if "history" not in st.session_state:
    st.session_state.history = [PERSONA]  # what the model sees
    st.session_state.screen = []          # what you see


def show(role, text):
    st.session_state.screen.append((role, text))


def remember(question, answer):
    """Add sidebar results to the chat so follow-up questions make sense."""
    st.session_state.history += [HumanMessage(content=question), AIMessage(content=answer)]
    show("user", question)
    show("assistant", answer)


with st.sidebar:
    st.header("Study tools")
    topic = st.text_input("Topic", placeholder="SQL window functions").strip()
    level = st.selectbox("Level", ["school", "college", "professional"], index=1)
    explain = st.button("Explain")
    flashcards = st.button("Flashcards")
    summarise = st.button("Summarise my notes")
    if st.button("Clear chat"):
        st.session_state.history = [PERSONA]
        st.session_state.screen = []

if (explain or flashcards) and not topic:
    st.sidebar.warning("Type a topic first.")
elif explain or flashcards:
    try:
        with st.spinner("Thinking..."):
            if explain:
                answer = explain_chain.invoke({"topic": topic, "level": level})
                remember(f"Explain {topic} ({level} level)", answer)
            else:
                cards = make_flashcards(topic).cards
                answer = "\n\n".join(f"**Q:** {c.question}  \n**A:** {c.answer}" for c in cards)
                remember(f"Flashcards on {topic}", answer)
    except Exception as error:
        st.error(f"Something went wrong: {error}")

if summarise:
    try:
        with st.spinner("Reading your notes..."):
            remember("Summarise my notes", summarise_chain.invoke(load_all(DATA_DIR)))
    except Exception as error:
        st.error(f"Something went wrong: {error}")

for role, text in st.session_state.screen:
    with st.chat_message(role):
        st.markdown(text)

if user_text := st.chat_input("Ask StudyBuddy anything"):
    with st.chat_message("user"):
        st.markdown(user_text)
    try:
        with st.spinner("Thinking..."):
            reply, st.session_state.history = chat(st.session_state.history, user_text, keep=KEEP_LAST)
        show("user", user_text)
        show("assistant", reply)
        with st.chat_message("assistant"):
            st.markdown(reply)
    except Exception as error:
        st.error(f"Something went wrong: {error}")