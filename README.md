# 📄 Document RAG — Document Q/A Tool

This repository implements a **Document Upload and Q/A Tool** using **Retrieval Augmented Generation (RAG)**. Users can upload documents in **PDF, DOCX, TXT, or Markdown (.md)** format and ask questions related to the content of the uploaded documents.

The backend is served through **FastAPI**, and the user interface is implemented using **Streamlit**.

---

## 🚀 Features

- 📁 Upload documents (PDF, DOCX, TXT, Markdown)
- 🧠 Perform semantic search using LangChain + Chroma vector store
- 💬 Ask questions based on document content
- 🧩 FastAPI backend with streaming status updates
- 🪶 Light and responsive Streamlit frontend

---

## 📦 Folder Structure

```
Document-RAG/
│
├── app/
│   ├── app.py              # Streamlit frontend calling FastAPI
│   ├── main.py             # Streamlit Cloud entrypoint
│   ├── rag.py              # RAG implementation (LangChain + Chroma)
│   ├── schema.py           # Pydantic schemas for FastAPI
│   ├── server.py           # FastAPI backend
│   └── resources/          # For storing uploaded docs + vector DB
│
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🛠 Installation

1️⃣ Clone the repository

```bash
git clone https://github.com/sumitjoshi10/Document-RAG.git
cd Document-RAG/app
```

2️⃣ Create and activate a virtual environment

```bash
# Mac/Linux
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

## ⚡ Running the App

### Start the FastAPI Backend

```bash
uvicorn app.server:app --reload --host 0.0.0.0 --port 8000
```

Backend API URL:
```
http://localhost:8000
```

Docs UI:
```
http://localhost:8000/docs
```

### Start the Streamlit Frontend

```bash
streamlit run app/app.py
```

Streamlit UI (frontend) will open at:
```
http://localhost:8501
```

---

## 📄 How It Works

### 🗂 Document Upload

The user can upload a document in one of the supported formats. The document is processed:

1. Loaded using the correct loader (PDF/DOCX/Markdown/TXT)
2. Converted into text chunks
3. Embedded and stored in a vector store (Chroma)

### 💬 Querying the Document

Once a document is processed:

- User types a question
- App sends query to FastAPI `/query` endpoint
- Backend performs semantic search + LLM reasoning
- Answer is returned in the chat UI

---

## 🧠 Backend API Endpoints

### Upload Document

```
POST /upload
```

- Takes a file
- Processes it
- Returns real-time status messages

### Ask a Question

```
POST /query
```

- Accepts a JSON body with a query
- Returns the generated answer

Example request:

```json
{
  "query": "What is this document about?"
}
```

## 📸 App Demo
Users can upload documents through the web app and instantly receive answers related to the uploaded documents.

![App Demo](snapshot/image.png)


🌐 Live Demo:  
👉 [RAG Document Q/A Tool](https://car-damage-prediction-01.streamlit.app/)  

---

## 🧠 Recommended Enhancements

- Add authentication (JWT/OAuth)
- Store user conversation history
- Enable multiple document uploads
- Add support for more file types (e.g., PPTX)
- Add PDF OCR support

---

## ❤️ Acknowledgements

- LangChain & ChromaDB communities
- HuggingFace for embeddings & GROQ for LLM support

---

## 🤝 Contributing

1. Fork the repo
2. Create feature branch
3. Commit & push
4. Open a pull request

---

## 📞 Contact

Created by **Sumit Joshi**  
GitHub: https://github.com/sumitjoshi10  
LinkedIn: https://www.linkedin.com/in/sumitjoshi10/
