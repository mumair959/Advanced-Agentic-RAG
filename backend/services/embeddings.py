from sentence_transformers import SentenceTransformer
from services.cache import get_cache, set_cache

model = SentenceTransformer("all-MiniLM-L6-v2")

def embed(texts):

    key = f"embed:{hash(str(texts))}"

    cached = get_cache(key)
    if cached:
        return cached

    result = model.encode(texts).tolist()

    set_cache(key, result, ttl=3600)
    return result