import os
import sys
from rag.pdf_reader import read_pdf
from rag.chunker import chunk_pages
from rag.embedder import embed
from rag.vector_store import VectorStore


def ingest(pdf_path, folder="index"):
    pages = read_pdf(pdf_path)
    chunks = chunk_pages(pages)
    if not chunks:  # no text: don't overwrite a good index with an empty one
        return VectorStore()
    vectors = embed([c["text"] for c in chunks])
    store = VectorStore()
    store.add(chunks, vectors)
    os.makedirs(folder, exist_ok=True)
    store.save(folder)
    print(f"{len(pages)} pages -> {len(chunks)} chunks -> vectors {vectors.shape}, saved to {folder}/")
    return store


if __name__ == "__main__":
    ingest(sys.argv[1])
