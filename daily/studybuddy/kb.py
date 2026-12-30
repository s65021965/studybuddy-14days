from langchain_chroma import Chroma
from fastembed import TextEmbedding
from langchain_core.embeddings import Embeddings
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


class LocalEmbeddings(Embeddings):
    """Use fastembed directly (LangChain's wrapper misreads version 0.10.0)."""

    def __init__(self):
        self.model = TextEmbedding(model_name=MODEL)

    def embed_documents(self, texts):
        return [vector.tolist() for vector in self.model.embed(texts)]

    def embed_query(self, text):
        return self.embed_documents([text])[0]


def get_embeddings():
    """A small embedding model that runs on your own computer."""
    return LocalEmbeddings()


def get_index(docs, persist_directory):
    """Open the saved Chroma index, building it only if it is empty."""
    store = Chroma(
        collection_name="studybuddy",
        embedding_function=get_embeddings(),
        persist_directory=str(persist_directory),
    )
    if not store.get(limit=1)["ids"]:
        store.add_documents(split_docs(docs))
    return store