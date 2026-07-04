# AgentFlow-AI

**A Multi-Agent AI System built using LangChain, LangGraph, and RAG architecture** — designed to intelligently plan, retrieve, search, generate, and review responses using multiple specialized agents.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![LangChain](https://img.shields.io/badge/LangChain-Framework-green)
![LangGraph](https://img.shields.io/badge/LangGraph-Orchestration-orange)
![License](https://img.shields.io/badge/License-MIT-lightgrey)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

---

## 📌 Overview

**AgentFlow-AI** is an advanced AI orchestration system that simulates a real-world AI pipeline using multiple cooperating agents:

| Agent | Role |
|---|---|
| 🧠 **Planner Agent** | Breaks the user query into actionable steps |
| 📚 **RAG Agent** | Retrieves knowledge from a vector database |
| 🌐 **Search Agent** | Fetches real-time external information |
| ✍️ **Generator Agent** | Produces the final response |
| 🔍 **Reviewer Agent** | Validates and improves the output |
| 🎛 **Supervisor Agent** | Controls the full workflow execution |

Built using **LangGraph** for workflow orchestration and **LangChain** for LLM + retrieval pipelines.

---

## 🏗️ Architecture

\`\`\`
User Query
    ↓
Supervisor Agent
    ↓
Planner Agent
    ↓
    ├── RAG Agent (Vector DB Retrieval)
    ├── Search Agent (Web / External Data)
    ↓
Generator Agent
    ↓
Reviewer Agent
    ↓
Final Response
\`\`\`

---

## ⚙️ Tech Stack

### Backend
- Python 3.10+
- LangChain
- LangGraph
- OpenAI / Gemini APIs
- FAISS / Chroma (Vector Database)
- Pydantic
- FastAPI *(optional)*

### Frontend
- React.js
- Tailwind CSS

---

## 📁 Project Structure

\`\`\`
agentflow-ai/
│
├── app/
│   ├── agents/         # Planner, RAG, Search, Generator, Reviewer
│   ├── graph/           # LangGraph workflow definition
│   ├── rag/             # Loader, splitter, embeddings, vector store
│   ├── utils/           # Helper utilities
│   ├── frontend/        # React UI
│
├── data/                # Raw documents
├── vector_db/           # Vector storage (ignored in git)
├── tests/               # Unit tests for pipeline
│
├── requirements.txt
└── README.md
\`\`\`

---

## 🔄 RAG Pipeline

1. **Load** documents (Loader)
2. **Split** into chunks (Text Splitter)
3. **Generate** embeddings (HuggingFace / OpenAI)
4. **Store** in vector database (FAISS / Chroma)
5. **Retrieve** relevant chunks via similarity search
6. **Pass** context to LLM for response generation

---

## 🧪 Testing

Run individual components:

\`\`\`bash
python -m tests.test_rag
python -m tests.test_splitter
python -m tests.test_graph
\`\`\`

---

## 🚀 Getting Started

### 1. Clone the Repository

\`\`\`bash
git clone git@github.com:harshitp002/AgentFlow-AI.git
cd AgentFlow-AI
\`\`\`

### 2. Create Virtual Environment

\`\`\`bash
python3 -m venv .venv
source .venv/bin/activate
\`\`\`

### 3. Install Dependencies

\`\`\`bash
pip install -r requirements.txt
\`\`\`

### 4. Set Environment Variables

Create a `.env` file:

\`\`\`env
OPENAI_API_KEY=your_key
HUGGINGFACE_API_KEY=your_key
\`\`\`

### 5. Run Ingestion Pipeline

\`\`\`bash
python -m app.rag.ingest
\`\`\`

### 6. Run Tests

\`\`\`bash
python -m tests.test_rag
\`\`\`

---

## 🧠 Key Features

- ✅ Multi-agent orchestration using LangGraph
- ✅ Hybrid RAG (Vector + Reasoning + Search)
- ✅ Modular agent-based architecture
- ✅ Extensible workflow system
- ✅ Clean separation of concerns
- ✅ Production-ready project structure

---

## 📌 Future Improvements

- [ ] Add FastAPI backend
- [ ] Add authentication system
- [ ] Deploy vector DB (Pinecone / Weaviate)
- [ ] Add streaming responses
- [ ] Add React chat UI improvements
- [ ] Dockerize full system

---

## ⚠️ Important Notes

- Do **NOT** commit `.env`, `.venv`, or `vector_db/`
- Store embeddings externally in production
- Keep API keys secure

---

## 👨‍💻 Author

**Harshit Paliwal**

---

### ⭐ If you like this project, give it a star!
