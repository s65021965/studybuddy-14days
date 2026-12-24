from pathlib import Path

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from studybuddy.llm import get_llm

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

# Step 1: topic + level -> explanation
explain_chain = explain_prompt | llm | parser

# Step 2: explanation -> three revision points
study_chain = {"explanation": explain_chain} | revise_prompt | llm | parser


if __name__ == "__main__":
    topics = ["SQL LEFT JOIN", "SQL window functions", "SQL CTEs"]
    inputs = [{"topic": topic, "level": "college"} for topic in topics]
    results = study_chain.batch(inputs)

    sections = []
    for topic, points in zip(topics, results):
        print(f"\n== {topic} ==\n{points}")
        sections.append(f"## {topic}\n\n{points}\n")

    out = Path(__file__).resolve().parent.parent / "day04.md"
    out.write_text(
        "# Day 04: Prompt templates and my first chain\n\n"
        "**Workflow vs agent:** in a workflow my code fixes the steps in advance, "
        "while an agent lets the model decide which step or tool comes next.\n\n"
        + "\n".join(sections),
        encoding="utf-8",
    )
    print("\nSaved", out)