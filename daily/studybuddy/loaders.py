from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader, TextLoader


def load_all(folder):
    """Load every PDF and text file in a folder into a list of Documents."""
    docs = []
    for path in sorted(Path(folder).iterdir()):
        if not path.is_file():
            continue  # skip folders, even ones named like a PDF
        suffix = path.suffix.lower()
        if suffix == ".pdf":
            docs += PyPDFLoader(str(path)).load()      # one Document per page
        elif suffix == ".txt":
            docs += TextLoader(str(path), encoding="utf-8").load()
    return docs