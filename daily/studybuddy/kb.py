from langchain_community.embeddings import FastEmbedEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150
MODEL = "sentence-transformers/all-MiniLM-L6-v2"


def split_docs(docs, chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP):
    """Cut documents into overlapping chunks, preferring natural breaks."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=min(chunk_overlap, chunk_size // 5),
        separators=["\n\n", "\n", ". ", " ", ""],
        keep_separator="end",
    )
    return splitter.split_documents(docs)


def get_embeddings():
    """A small embedding model that runs on your own computer."""
    return FastEmbedEmbeddings(model_name = MODEL)