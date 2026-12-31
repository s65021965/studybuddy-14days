# Day 11 – Building a RAG-Based StudyBuddy

## 🎯 Objective

Today's objective was to implement Retrieval-Augmented Generation (RAG) in StudyBuddy using LangChain.

The goal was to enable the application to answer questions using the information available in personal study notes rather than relying entirely on the LLM's pretrained knowledge.

## 🛠️ Implementation

The following components were explored and implemented:

1. Document loading – Loading relevant study notes.
2. Text splitting – Dividing documents into smaller chunks.
3. Embeddings – Converting text into numerical representations.
4. Vector storage – Storing document embeddings for retrieval.
5. Retriever – Fetching relevant information based on user questions.
6. RAG Chain – Connecting retrieval with the language model.
7. Source attribution – Displaying the document name and page information supporting each answer.

## 🧪 Challenge Experiment

I tested seven questions:

- Five questions whose answers were available in the study notes.
- Two questions whose answers were deliberately excluded from the knowledge base.

### Expected behaviour

For questions supported by the notes, StudyBuddy should generate an answer with its corresponding source and page information.

For questions not supported by the notes, StudyBuddy should respond:

"I don't know."

This helps reduce hallucinations and encourages grounded responses.

## 💡 Key Learning

RAG connects information retrieval with language generation.

Instead of depending exclusively on the model's internal knowledge, the system retrieves relevant document chunks and uses them as context to generate an answer.

Source attribution also makes the responses more transparent and verifiable.

## 🚀 Project Update

StudyBuddy v0.2 introduces an **Ask My Notes** mode, allowing users to interact with their study material through a retrieval-based question-answering system.

#AIChallenge #LangChain #RAG #GenerativeAI #Python #StudyBuddy
