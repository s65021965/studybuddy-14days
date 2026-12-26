import sys
from pathlib import Path

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

from studybuddy.llm import get_llm

PERSONA = SystemMessage(content=(
    "You are StudyBuddy, a friendly study companion. Encourage the learner and "
    "keep answers short and clear. After any explanation, ask one question to "
    "check understanding. Do not invent facts: if you do not know something, "
    "or were never told it, say so."
))
KEEP_LAST = 4

llm = get_llm()


def trim(history, keep=KEEP_LAST):
    """Keep the system message plus the last `keep` messages."""
    system, rest = history[0], history[1:]
    return [system] + rest[-keep:]


def chat(history, user_text, keep=None):
    """Return (reply, updated_history). With keep set, old messages are dropped."""
    if keep:
        history = trim(history, keep)
    history = history + [HumanMessage(content=user_text)]
    reply = llm.invoke(history).content
    return reply, history + [AIMessage(content=reply)]


if __name__ == "__main__":
    keep = KEEP_LAST if "--trim" in sys.argv else None
    title = f"After trimming (last {KEEP_LAST} messages)" if keep else "Before trimming (full history)"
    print(f"{title}. Type 'exit' to stop.")

    history, log = [PERSONA], []
    while True:
        user_text = input("\nYou: ").strip()
        if user_text.lower() == "exit":
            break
        if not user_text:
            continue
        sent = len(trim(history, keep) if keep else history) + 1
        reply, history = chat(history, user_text, keep)
        print(f"StudyBuddy: {reply}\n[messages sent: {sent}]")
        log.append(f"**You:** {user_text}\n\n**StudyBuddy:** {reply}\n\n_Messages sent: {sent}_\n")

    out = Path(__file__).resolve().parent.parent / "day06.md"
    heading = "" if out.exists() else "# Day 06: A chatbot that remembers\n\n"
    with out.open("a", encoding="utf-8") as file:
        file.write(f"{heading}## {title}\n\n" + "\n".join(log) + "\n")
    print("Saved", out)