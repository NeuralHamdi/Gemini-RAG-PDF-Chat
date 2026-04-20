# 🤖 Gemini RAG PDF Chat

> An AI-powered Q&A assistant that lets you **chat with any PDF document** — built with **Python**, **LangChain**, **Google Gemini**, and **ChromaDB** using a full RAG (Retrieval-Augmented Generation) architecture.

[![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=flat&logo=python)](https://python.org)
[![LangChain](https://img.shields.io/badge/LangChain-Orchestration-1C3C3C?style=flat)](https://langchain.com)
[![Gemini](https://img.shields.io/badge/Google_Gemini-2.5_Flash-4285F4?style=flat&logo=google)](https://deepmind.google/gemini)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

---

## 📌 About

**Gemini RAG PDF Chat** is an intelligent document assistant that allows users to ask natural language questions about the content of any PDF file. Instead of manually reading through long documents (syllabi, reports, research papers), simply upload a PDF and ask your questions directly.

The project implements a **RAG (Retrieval-Augmented Generation)** architecture to overcome LLM context window limits and significantly reduce hallucinations by grounding answers in the actual document content.

---

## ✨ Features

- **PDF Ingestion** — Intelligent chunking and indexing of long documents
- **Vector Database** — Local ChromaDB storage for persistent semantic knowledge
- **Semantic Search** — HuggingFace embeddings (`all-MiniLM-L6-v2`) with **MMR** (Maximum Marginal Relevance) for diverse, relevant chunk retrieval
- **Generative AI** — Answers powered by **Google Gemini 2.5 Flash**
- **Source Citation** — The assistant logs the exact PDF pages used to generate each answer
- **Fully Local Embeddings** — No external API calls for the embedding step

---

## 🏗️ Architecture (RAG Pipeline)

```
PDF File
   │
   ▼
Text Extraction & Chunking (ingest.py)
   │
   ▼
HuggingFace Embeddings (all-MiniLM-L6-v2)
   │
   ▼
ChromaDB Vector Store (local)
   │
   ▼
User Question
   │
   ▼
Semantic Search + MMR Retrieval
   │
   ▼
Context + Question → Google Gemini 2.5 Flash
   │
   ▼
Answer + Source Pages
```

---

## 🛠️ Tech Stack

| Technology | Role |
|---|---|
| Python 3.12+ | Core language |
| LangChain | RAG orchestration & chain management |
| Google Gemini API | Large language model (generation) |
| HuggingFace Transformers | Sentence embeddings |
| ChromaDB | Local vector store |
| `uv` | Fast Python package manager |

---

## 📁 Project Structure

```
Gemini-RAG-PDF-Chat/
├── data/              # Place your PDF files here
├── chroma_db/         # Vector database (auto-generated after ingestion)
├── chat.py            # Chatbot logic & RAG chain
├── config.py          # Central configuration (model, chunk size, etc.)
├── ingest.py          # PDF loading, chunking & embedding script
├── main.py            # Entry point — interactive menu
├── pyproject.toml     # Project dependencies
└── .env               # API keys (not included in repo — see below)
```

---

## 🚀 Getting Started

### Prerequisites
- Python >= 3.12
- A [Google Gemini API key](https://aistudio.google.com/app/apikey)
- `uv` (recommended) or `pip`

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/NeuralHamdi/Gemini-RAG-PDF-Chat.git
cd Gemini-RAG-PDF-Chat

# 2. Install dependencies
uv sync
# or: pip install -r requirements.txt

# 3. Set up environment variables
cp .env.example .env
# Edit .env and add your Google API key:
# GOOGLE_API_KEY=your_api_key_here
```

### Usage

```bash
python main.py
```

- **Option 1** — Load & index a PDF (place it in the `data/` folder first)
- **Option 2** — Ask questions about the indexed document

---

## 💡 Example Use Case

```
> python main.py

[1] Load a new PDF
[2] Chat with the document

Choice: 1
✅ PDF indexed successfully — 142 chunks stored in ChromaDB.

Choice: 2
Your question: What are the evaluation criteria for the final exam?

🤖 Answer: According to page 12 of the document, the final exam accounts for 40% of the grade...
📄 Sources: page 12, page 13
```

---

## 👤 Author

**Ahmed Hamdi** — [@NeuralHamdi](https://github.com/NeuralHamdi)

---

## 📄 License

Licensed under the [MIT License](https://opensource.org/licenses/MIT).
