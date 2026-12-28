import time
from pathlib import Path

from bs4 import SoupStrainer
from langchain_community.document_loaders import PyPDFLoader, TextLoader, WebBaseLoader

from studybuddy.chains import map_reduce_summary, stuff_summary

HERE = Path(__file__).resolve().parent
URL = "https://en.wikipedia.org/wiki/Window_function_(SQL)"

data_dir = HERE / "data"

print("Data folder:", data_dir.resolve())
print("Folder exists:", data_dir.exists())
print("Files found:", list(data_dir.iterdir()))

sources = {
    "PDF": PyPDFLoader(str(next((HERE / "data").glob("*.pdf")))).load(),
    "Web page": WebBaseLoader(
        URL,
        header_template={"User-Agent": "StudyBuddy learning project"},
        bs_kwargs={"parse_only": SoupStrainer(id="mw-content-text")},
    ).load(),
    "Text file": TextLoader(str(next((HERE / "data").glob("*.txt"))), encoding = "utf-8").load(),
}

report = ["# Day 08: Loading and summarising documents\n", "## What each loader returned\n"]
for name, docs in sources.items():
    line = f"- **{name}:** {len(docs)} document(s). First metadata: `{docs[0].metadata}`"
    print(line)
    report.append(line)

for title, method, name in [("Stuff (web page)", stuff_summary, "Web page"),
                            ("Map-reduce (PDF)", map_reduce_summary, "PDF")]:
    start = time.perf_counter()
    summary = method(sources[name])
    seconds = time.perf_counter() - start
    print(f"\n== {title}: {seconds:.1f}s ==\n{summary}")
    report.append(f"\n## {title}: {seconds:.1f} seconds\n\n{summary}")

report.append("\n## My comparison\n\n- More complete: \n- Faster: \n")
(HERE / "day08.md").write_text("\n".join(report), encoding = "utf-8")
print("\nSaved day08.md")