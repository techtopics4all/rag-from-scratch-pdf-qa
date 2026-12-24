import os
from fastapi import FastAPI, UploadFile, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from ingest import ingest
from rag.qa import answer

app = FastAPI(title="PDF Q&A")
store = None  # the vector store for the uploaded PDF


class Question(BaseModel):
    question: str


@app.get("/")
def home():
    return FileResponse("static/index.html")


@app.post("/upload")
async def upload(file: UploadFile):
    global store
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(400, "Please upload a PDF file.")
    os.makedirs("uploads", exist_ok=True)
    path = os.path.join("uploads", os.path.basename(file.filename))
    with open(path, "wb") as f:
        f.write(await file.read())
    new_store = ingest(path)
    if not new_store.chunks:
        raise HTTPException(400, "No text found. Is this a scanned PDF?")
    store = new_store
    return {"file": file.filename, "chunks": len(store.chunks)}


@app.post("/ask")
def ask(q: Question):
    if store is None:
        raise HTTPException(400, "Upload a PDF first.")
    return answer(store, q.question)
