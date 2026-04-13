import ollama

MODEL = "llama3.2:1b"

def generate(prompt: str):
    res = ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}]
    )
    return res["message"]["content"]


# FAST LLM (for routing)
def generate_fast(prompt: str):
    res = ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        options={
            "num_predict": 10,
            "temperature": 0
        }
    )
    return res["message"]["content"]


def stream_generate(prompt: str):
    stream = ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        stream=True
    )

    for chunk in stream:
        yield chunk["message"]["content"]