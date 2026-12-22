
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

def get_llm(temperature=0):
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("Groq API key not found. Check your .env file.")

    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=temperature,
        api_key=api_key
    )

    return llm

if __name__ == "__main__":
    llm = get_llm()
    response = llm.invoke("Explain artificial intelligence in one sentence.")
    print(response.content)