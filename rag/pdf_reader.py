from pypdf import PdfReader


def read_pdf(path):
    """Read a PDF and return one dict per page: {"page": 1, "text": "..."}."""
    reader = PdfReader(path)
    pages = []
    for number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        text = " ".join(text.split())  # join broken lines, remove extra spaces
        if text:
            pages.append({"page": number, "text": text})
    return pages


if __name__ == "__main__":
    import sys
    pages = read_pdf(sys.argv[1])
    print(f"{len(pages)} pages")
    for p in pages:
        print(f"page {p['page']}: {len(p['text'])} chars | {p['text'][:60]}...")
