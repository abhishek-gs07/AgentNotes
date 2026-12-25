from pypdf import PdfReader

def read_pdf(path):
    reader = PdfReader(path)
    pages = []
    for page in reader.pages:
        pages.append(page.extract_text() or "")
    return pages

def make_chunks(pages, size=800, overlap=150):
    chunks = []
    for page_number, text in enumerate(pages, start=1):
        start = 0
        while start < len(text):
            piece = text[start:start + size]
            if len(piece)>=50:
                chunks.append({"page": page_number, "text": piece})
            start += size - overlap
    return chunks

