from pypdf import PdfReader
from services.embeddings import embed
import faiss
import numpy as np

docs = []
index = None

def init_pdf():

    global docs, index

    reader = PdfReader("data/sample.pdf")

    text = ""
    for p in reader.pages:
        text += p.extract_text()

    words = text.split()
    docs = [" ".join(words[i:i+200]) for i in range(0, len(words), 200)]

    emb = embed(docs)

    index = faiss.IndexFlatL2(len(emb[0]))
    index.add(np.array(emb))

init_pdf()

def ask_pdf_rag(q):

    q_emb = embed([q])
    _, idx = index.search(np.array(q_emb), 3)

    context = "\n".join([docs[i] for i in idx[0]])

    return {"context": context}