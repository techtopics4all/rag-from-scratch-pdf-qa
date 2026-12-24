import sys
from rag.embedder import embed
from rag.vector_store import VectorStore

store = VectorStore.load("index")
question = sys.argv[1]
for hit in store.search(embed([question])[0], k=3):
    print(f"{hit['score']:.3f}  page {hit['page']}  {hit['text'][:70]}...")
