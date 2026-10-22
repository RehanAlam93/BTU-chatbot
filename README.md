# 🤖 Bikaner Technical University (BTU) RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot designed to answer queries about Bikaner Technical University (BTU) accurately by retrieving information from the official website and utilizing a Groq-powered Large Language Model (LLM).

---

## 🚀 Features

- **Automated Web Scraping:** Scrapes live data from the BTU website (`https://btu.ac.in`) with robust fallback mechanisms.
- **Vector Embeddings & Storage:** Uses HuggingFace embeddings (`sentence-transformers/all-MiniLM-L6-v2`) and ChromaDB for efficient semantic search.
- **Context-Aware Responses:** Leverages LangChain and Groq LLMs to answer questions strictly based on retrieved institutional data.
- **Interactive UI:** Built with Streamlit for a clean, responsive, and user-friendly chat interface.
- **Secure Configuration:** Uses environment variables (`.env`) to handle API keys securely.

---

## 🛠️ Tech Stack

- **Python** (3.10+)
- **LangChain** / **LangChain-Chroma** / **LangChain-HuggingFace** / **LangChain-Groq**
- **Streamlit** (Frontend Web App)
- **BeautifulSoup4 & Requests** (Web Scraping)
- **ChromaDB** (Vector Database)
- **HuggingFace** (Embeddings)
- **Groq API** (LLM Engine)

---

## 📁 Project Structure

```text
web-chatbot/
│
├── scrape.py           # Scrapes website data and handles local text fallback
├── embed_data.py       # Splits text, creates embeddings, and stores in ChromaDB
├── app.py              # Streamlit frontend chat application
├── requirements.txt    # Project dependencies
├── .env                # Environment variables (API keys - DO NOT COMMIT)
├── .gitignore          # Git ignore rules for sensitive/generated files
└── README.md           # Project documentation