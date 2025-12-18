from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pathlib import Path
import shutil

from app.schema import  QueryRequest, QueryResponse
from app.rag import process_documents, rag_chain

# ------------------ CONFIG ------------------
UPLOAD_DIR = Path("resources/uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

# ------------------ APP ------------------
app = FastAPI(title="Document RAG API")

# ------------------ CORS ------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # Allow requests from ANY frontend
    allow_credentials=True,   # Allow cookies / auth headers
    allow_methods=["*"],      # Allow GET, POST, PUT, DELETE, etc.
    allow_headers=["*"],      # Allow all headers
)

# ------------------ ROUTES ------------------

@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    """
    Upload and process a document (PDF, DOCX, TXT, MD)
    """
    file_path = UPLOAD_DIR / file.filename

    # Save uploaded file
    with file_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    status_messages = []

    # process_documents is a generator (uses yield)
    def event_stream():
        for status in process_documents(str(file_path)):
            yield status + "\n"
            
    return StreamingResponse(
        event_stream(),
        media_type="text/plain"
    )
    


@app.post("/query", response_model=QueryResponse)
async def query_document(request: QueryRequest):
    """
    Ask a question against the processed document
    """
    answer = rag_chain(request.query)

    return QueryResponse(
        answer=answer
    )