import random
from pathlib import Path

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, Quiz

llm = get_llm()
parser = StrOutputParser()

explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You explain topics to a {level} learner in under 120 words."),
    ("human", "Explain {topic}."),
])

revise_prompt = ChatPromptTemplate.from_messages([
    ("system", "You write short, accurate revision notes."),
    ("human", "Turn this explanation into exactly three revision points:\n\n{explanation}"),
])

flashcard_prompt = ChatPromptTemplate.from_messages([
    ("system", "You write accurate study flashcards."),
    ("human", "Make exactly five flashcards about {topic}."),
])

quiz_prompt = ChatPromptTemplate.from_messages([
    ("system", "You write accurate quiz questions with only one correct option."),
    ("human", "Write exactly three multiple-choice questions about {topic}."),
])

explain_chain = explain_prompt | llm | parser
study_chain = {"explanation": explain_chain} | revise_prompt | llm | parser


def make_flashcards(topic):
    chain = flashcard_prompt | llm.with_structured_output(FlashcardSet)
    return chain.with_retry(stop_after_attempt=3).invoke({"topic": topic})


def make_quiz(topic):
    chain = quiz_prompt | llm.with_structured_output(Quiz)
    return chain.with_retry(stop_after_attempt=3).invoke({"topic": topic})


def ask(number, item):
    """Ask one question with shuffled options. Return True if answered correctly."""
    correct = item.options[item.correct_index]
    options = random.sample(item.options, len(item.options))
    print(f"\nQ{number}. {item.question}")
    for letter, option in zip("ABCD", options):
        print(f"  {letter}) {option}")

    choice = ""
    while choice not in ("A", "B", "C", "D"):
        choice = input("Your answer (A-D): ").strip().upper()

    right = options["ABCD".index(choice)] == correct
    print("Correct!" if right else f"Wrong. Answer: {correct}")
    return right


if __name__ == "__main__":
    topic = "SQL window functions"
    cards = make_flashcards(topic).cards
    quiz = make_quiz(topic).questions

    print(f"\n=== Flashcards: {topic} ===")
    for card in cards:
        print(f"\nQ: {card.question}\nA: {card.answer}")

    print("\n=== Quiz ===")
    score = sum(ask(number, item) for number, item in enumerate(quiz, 1))
    print(f"\nScore: {score}/{len(quiz)}")

    lines = [f"# Day 05: Structured output\n\nTopic: {topic}\n\n## Flashcards\n"]
    lines += [f"- **{c.question}** {c.answer}" for c in cards]
    lines.append("\n## Quiz\n")
    for number, item in enumerate(quiz, 1):
        lines.append(f"{number}. {item.question} (Answer: {item.options[item.correct_index]})")
    lines.append(f"\nMy score: {score}/{len(quiz)}")

    out = Path(__file__).resolve().parent.parent / "day05.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("Saved", out)