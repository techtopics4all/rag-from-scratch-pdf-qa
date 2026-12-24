# RAG From Scratch: a PDF question answering app

Code for the Coder World video **"RAG From Scratch | Build a PDF Question-Answering App"**.

Upload a PDF, ask a question in plain English, and get an answer with the page numbers it came from.
Everything is written from scratch in plain Python, so you can read every line:

| Step | File | What it does |
|---|---|---|
| 1 | `rag/pdf_reader.py` | Reads the text of every page with pypdf |
| 2 | `rag/chunker.py` | Splits pages into chunks of whole sentences (400 characters, 1 sentence overlap) |
| 3 | `rag/embedder.py` | Turns text into vectors with WordLlama (256 numbers, runs on any laptop) |
| 4 | `rag/vector_store.py` | A tiny vector database: dot-product search, save and load |
| 5 | `ingest.py`, `search.py` | Read, chunk, embed and save a PDF; try the search on its own |
| 6 | `rag/llm.py` | Asks a local model (Llama 3.2 3B) through Ollama |
| 7 | `rag/qa.py` | Retrieve the best chunks, build the prompt, answer with [page N] citations |
| 8 | `app.py` | FastAPI app: `POST /upload` and `POST /ask` |
| 9 | `static/index.html` | The web page |
| Tests | `tests/eval_retrieval.py` | 12 questions with known pages: top 1 and top 3 hit rates for 3 chunk sizes |

## Setup

You need Python 3.13 (3.11 or newer should work) and [Ollama](https://ollama.com).

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
ollama pull llama3.2:3b            # about 2 GB, once
```

`tokenizers` is pinned to 0.23.3 on purpose: the 1.0.0 preview on PyPI breaks WordLlama
(`AttributeError: 'tokenizers.Tokenizer' object has no attribute 'enable_padding'`).

## Run it

```bash
python data/make_sample_pdf.py               # makes data/handbook.pdf (a fictional sample handbook)
python ingest.py data/handbook.pdf           # read, chunk, embed, save to index/
python search.py "How much time off do I get each year?"
python -m rag.qa "How many vacation days do I get?"
uvicorn app:app --reload                     # then open http://localhost:8000
python tests/eval_retrieval.py               # measure the search
```

Each module also runs on its own, for example `python -m rag.chunker data/handbook.pdf`.

## Use another model

Only `rag/llm.py` knows which model answers. Keep the `ask_llm(prompt)` function and change its body
to use another Ollama model or a cloud model. Read API keys from environment variables, never from the code.

## Notes

- Northstar Robotics and its handbook are made up, for testing.
- Scanned PDFs (pictures of pages) have no text: add OCR first.
- The app keeps one document in memory for one user. For more, use a real vector database.
