import re


def split_sentences(text):
    """Split text after . ! or ? followed by a space."""
    return re.split(r"(?<=[.!?])\s+", text)


def chunk_pages(pages, max_chars=400, overlap=1):
    """Group sentences into chunks of up to max_chars characters.
    Each chunk stays on one page, so we always know which page it came from.
    The last `overlap` sentences of a chunk are repeated at the start of the next one."""
    chunks = []
    for page in pages:
        current = []
        for sentence in split_sentences(page["text"]):
            if current and len(" ".join(current + [sentence])) > max_chars:
                chunks.append({"id": len(chunks), "page": page["page"], "text": " ".join(current)})
                current = current[-overlap:] if overlap else []
                if len(" ".join(current + [sentence])) > max_chars:
                    current = []
            current.append(sentence)
        if current:
            chunks.append({"id": len(chunks), "page": page["page"], "text": " ".join(current)})
    return chunks


if __name__ == "__main__":
    import sys
    from rag.pdf_reader import read_pdf
    chunks = chunk_pages(read_pdf(sys.argv[1]))
    print(f"{len(chunks)} chunks")
    for c in chunks:
        print(f"#{c['id']:<2} page {c['page']}  {len(c['text']):3d} chars | {c['text'][:52]}...")
