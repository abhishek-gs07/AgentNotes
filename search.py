from dotenv import load_dotenv
from google import genai
from read_pdf import read_pdf, make_chunks

load_dotenv()   # reads your key from .env
client = genai.Client()

def embed(texts):
    result = client.models.embed_content(
        model="gemini-embedding-001", contents=texts)
    return [item.values for item in result.embeddings]

def similarity(a, b):   # higher = closer in meaning
    dot = sum(x * y for x, y in zip(a, b))
    size_a = sum(x * x for x in a) ** 0.5
    size_b = sum(y * y for y in b) ** 0.5
    return dot / (size_a * size_b)

chunks = make_chunks(read_pdf("notes.pdf"))[:50]  # small test
vectors = embed([c["text"] for c in chunks])

question = input("Ask: ")
q = embed([question])[0]

scored = [(similarity(q, v), c) for v, c in zip(vectors, chunks)]
scored.sort(key=lambda pair: pair[0], reverse=True)

for score, chunk in scored[:3]:
    print(round(score, 3), "| page", chunk["page"])
    print(chunk["text"][:200])