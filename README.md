# 📚 PDF RAG Chatbot

A Retrieval-Augmented Generation (RAG) based chatbot that enables users to ask questions from PDF documents using semantic search and local Large Language Models (LLMs).

The application extracts content from PDF files, converts them into vector embeddings, stores them in Qdrant, and retrieves relevant information to generate context-aware answers using Llama 3.

---

## Features

- PDF document ingestion and indexing
- Semantic search using vector embeddings
- Context-aware question answering
- Fully local setup using Ollama (no external API required)
- Interactive web interface built with Streamlit
- Fast retrieval using Qdrant Vector Database

---

## Tech Stack

| Technology | Purpose |
|------------|----------|
| Python | Backend Development |
| Streamlit | Web Interface |
| LangChain | RAG Pipeline |
| Ollama | Local LLM and Embeddings |
| Llama 3 | Question Answering |
| nomic-embed-text | Text Embeddings |
| Qdrant | Vector Database |
| PyPDF | PDF Processing |

---

## System Architecture

```text
PDF Document
      │
      ▼
PyPDFLoader
      │
      ▼
Text Chunking
      │
      ▼
Embeddings (nomic-embed-text)
      │
      ▼
Qdrant Vector Database
      │
      ▼
Similarity Search
      │
      ▼
Llama 3 (Ollama)
      │
      ▼
Generated Answer
```

---

## Project Structure

```text
pdf-rag-chatbot/
│
├── data/
│   └── Python_Study_Guide.pdf
├── app.py
├── backend.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/srija-23-create/pdf-rag-chatbot.git
cd pdf-rag-chatbot
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows**

```bash
venv\Scripts\activate
```

**Linux/Mac**

```bash
source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Install Required Models

```bash
ollama pull llama3
ollama pull nomic-embed-text
```

Verify:

```bash
ollama list
```

---

## Start Qdrant

```bash
docker run -p 6333:6333 qdrant/qdrant
```

---

## Index the PDF

Place your PDF inside the `data` folder and run:

```bash
python backend.py
```

---

## Run the Application

```bash
streamlit run app.py
```

Open in your browser:

```text
http://localhost:8501
```

---

## Example Questions

- What is Python?
- Explain Object-Oriented Programming.
- What are Python dictionaries?
- Explain exception handling in Python.

---

## Future Enhancements

- Multiple PDF uploads
- Chat history and conversation memory
- Source citation for answers
- Support for multiple document formats
- Docker Compose deployment
- User authentication

---

## Learning Outcomes

This project demonstrates practical implementation of:

- Retrieval-Augmented Generation (RAG)
- Vector Databases
- Semantic Search
- Large Language Models (LLMs)
- Prompt Engineering
- LangChain Framework
- End-to-End AI Application Development

---

## Author

**Srija Ayengar**
