from pypdf import PdfReader

def read_pdf(path):
    reader = PdfReader(path)
    pages = []
    for page in reader.pages:
        pages.append(page.extract_text() or "")
    return pages

pages = read_pdf("notes.pdf")
print("Total pages:", len(pages))
for number, text in enumerate(pages, start=1):
    print("--- Page", number, "---")
    print(text[:300])
    print(len(text))