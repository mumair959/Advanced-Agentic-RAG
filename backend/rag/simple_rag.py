import faiss
import numpy as np
from services.embeddings import embed

docs = [
    "Laravel is a PHP framework.",
    "FAISS is used for vector search.",
    "Ollama runs LLM locally."
]

emb = embed(docs)

index = faiss.IndexFlatL2(len(emb[0]))
index.add(np.array(emb))

def ask_simple_rag(q):

    q_emb = embed([q])
    _, idx = index.search(np.array(q_emb), 2)

    context = "\n".join([docs[i] for i in idx[0]])

    return {"context": context}