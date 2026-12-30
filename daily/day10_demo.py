from pathlib import Path

from studybuddy.kb import get_index
from studybuddy.loaders import load_all

HERE = Path(__file__).resolve().parent

QUESTIONS = [
    "What is a window function?",
    "What does PARTITION BY do?",
    "How is RANK different from DENSE_RANK?",
    "What does ORDER BY do inside OVER?",
    "Why can SUM be wrong after a join?",
]


def describe(doc):
    name = Path(doc.metadata["source"]).name
    page = f", page {doc.metadata['page'] + 1}" if "page" in doc.metadata else ""
    preview = " ".join(doc.page_content.split())[:120].replace("|", "/")
    return f"{name}{page}: {preview}"


store = get_index(load_all(HERE / "data"), HERE / "chroma_db")

report = ["# Day 10: Vector store and retrievers\n"]
for question in QUESTIONS:
    report.append(f"\n## {question}")
    searches = {
        "Similarity, k=2": store.similarity_search(question, k=2),
        "Similarity, k=6": store.similarity_search(question, k=6),
        "MMR, k=6": store.max_marginal_relevance_search(question, k=6, fetch_k=20),
    }
    for title, results in searches.items():
        report.append(f"\n**{title}**\n")
        report += [f"{i}. {describe(d)}" for i, d in enumerate(results, 1)]
    report.append("\nRight passage found? (yes/no): ")

report.append("\n## What I noticed\n\n- k=2 vs k=6: \n- Similarity vs MMR: \n")
(HERE / "day10.md").write_text("\n".join(report), encoding="utf-8")
print("\n".join(report))
print("\nSaved day10.md")