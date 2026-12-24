"""Check retrieval: for each question, is the page with the answer in the top k results?"""
import sys
sys.path.insert(0, ".")
from rag.pdf_reader import read_pdf
from rag.chunker import chunk_pages
from rag.embedder import embed
from rag.vector_store import VectorStore

TESTS = [
    ("How much time off do I get each year?", 2),
    ("How many unused days can I take into next year?", 2),
    ("Do I need a doctor's note when I'm sick?", 2),
    ("Can I work from Spain for a few weeks?", 3),
    ("Is there money for a desk or a chair?", 3),
    ("How long do I have to submit a receipt?", 4),
    ("Can I fly business class to Tokyo?", 4),
    ("What happens if I lose my laptop?", 5),
    ("How long must my password be?", 5),
    ("Is there money for books or training?", 6),
    ("When do I get a raise?", 6),
    ("What are the core hours?", 1),
]


def evaluate(max_chars, verbose=False):
    chunks = chunk_pages(read_pdf("data/handbook.pdf"), max_chars=max_chars)
    store = VectorStore()
    store.add(chunks, embed([c["text"] for c in chunks]))
    top1 = top3 = 0
    for question, page in TESTS:
        pages = [h["page"] for h in store.search(embed([question])[0], k=3)]
        top1 += pages[0] == page
        top3 += page in pages
        if verbose:
            print(f"{'PASS' if page in pages else 'FAIL'}  page {page} in {pages}  {question}")
    print(f"max_chars={max_chars:4d}  chunks={len(chunks):2d}  "
          f"top 1: {top1}/{len(TESTS)}  top 3: {top3}/{len(TESTS)}")


if __name__ == "__main__":
    if "-v" in sys.argv:
        evaluate(400, verbose=True)
    else:
        for size in (150, 400, 800):
            evaluate(size)
