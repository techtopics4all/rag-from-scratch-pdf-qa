from rag.embedder import embed
from rag.llm import ask_llm

PROMPT = """You answer questions about a document.
Use ONLY the sources below. After each fact, cite its page like [page 2].
If the sources do not contain the answer, say exactly:
"I couldn't find that in the document."

Sources:
{sources}

Question: {question}
Answer:"""


def build_prompt(question, hits):
    sources = "\n\n".join(f"[page {h['page']}] {h['text']}" for h in hits)
    return PROMPT.format(sources=sources, question=question)


def answer(store, question, k=4):
    """Retrieve the best chunks, then ask the model to answer from them."""
    query_vector = embed([question])[0]
    hits = store.search(query_vector, k=k)
    reply = ask_llm(build_prompt(question, hits))
    return {"answer": reply, "sources": hits}


if __name__ == "__main__":
    import sys
    from rag.vector_store import VectorStore
    result = answer(VectorStore.load("index"), sys.argv[1])
    print(result["answer"])
    print("\nSources:")
    for s in result["sources"]:
        print(f"  page {s['page']}  score {s['score']}  {s['text'][:60]}...")
