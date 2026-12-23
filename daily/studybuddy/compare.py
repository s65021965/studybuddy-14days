import time
from pathlib import Path

from llm import get_llm

MODELS = [
    ("groq", "openai/gpt-oss-120b"),
    ("groq", "openai/gpt-oss-20b"),
    ("ollama", "llama3.2:3b"),
]
PROMPTS = [
    "Explain a SQL LEFT JOIN to a beginner in under 80 words.",
    "Orders: 500 and 300. Order 1 has 2 items, order 2 has 1. After joining orders "
    "to items, what does SUM(order amount) return, and why?",
    "Write a SQL query for each user's 3rd transaction from "
    "transactions(user_id, spend, transaction_date).",
]

rows, answers = [], []
for provider, model in MODELS:
    llm = get_llm(provider=provider, model=model)
    for i, prompt in enumerate(PROMPTS, 1):
        start = time.perf_counter()
        try:
            text, seconds = llm.invoke(prompt).content, None
            seconds = f"{time.perf_counter() - start:.2f}"
        except Exception as error:
            text, seconds = f"ERROR: {error}", "failed"
        rows.append(f"| {model} | P{i} | {seconds} | _ |")
        answers.append(f"### {model} - P{i}\n\n{text}\n")
        print(model, f"P{i}", seconds)

out = Path(__file__).resolve().parent.parent / "day03.md"
out.parent.mkdir(exist_ok=True)
out.write_text(
    "# Day 03: Model comparison\n\n"
    "| Model | Prompt | Time (s) | Score (1-5) |\n|---|---|---|---|\n"
    + "\n".join(rows)
    + "\n\n## Prompts\n\n"
    + "\n".join(f"- P{i}: {p}" for i, p in enumerate(PROMPTS, 1))
    + "\n\n## Answers\n\n" + "\n".join(answers),
    encoding="utf-8",
)
print("Saved", out)