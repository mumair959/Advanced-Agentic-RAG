from fastapi import APIRouter, Depends, HTTPException, Header
from fastapi.responses import StreamingResponse

from core.security import create_token, verify_token
from models.request import QuestionRequest
from services.cache import get_cache, set_cache
from services.memory import save_message
from services.llm import stream_generate
from rag.agentic_rag import agentic_rag

router = APIRouter()

USER = {"email": "admin@test.com", "password": "123456"}


@router.post("/login")
def login(data: dict):
    if data["email"] == USER["email"] and data["password"] == USER["password"]:
        return {"access_token": create_token({"user": data["email"]})}
    raise HTTPException(401, "Invalid credentials")


def get_user(authorization: str = Header(...)):
    token = authorization.replace("Bearer ", "")
    return verify_token(token)


@router.post("/rag/chat")
def chat(req: QuestionRequest, user=Depends(get_user)):

    user_id = user["user"]

    cache_key = f"rag:{req.question}"
    cached = get_cache(cache_key)

    if cached:
        def cached_stream():
            yield cached["answer"]

        return StreamingResponse(cached_stream(), media_type="text/plain")

    save_message(user_id, "user", req.question)

    result = agentic_rag(req.question, user_id)

    def stream():

        full = ""

        yield "Processing...\n"

        prompt = f"""
You are an AI assistant.

Use the provided context to answer the question.

Rules:
- Return ONLY the final answer
- Do NOT include words like "Conversation", "Data", or explanations
- Format properly with paragraphs
- Use line breaks where needed

Context:
{result['data']}

Previous conversation (if useful):
{result['history']}

Question:
{req.question}
"""

        for chunk in stream_generate(prompt):
            full += chunk
            yield chunk

        save_message(user_id, "assistant", full)
        set_cache(cache_key, {"answer": full})

    return StreamingResponse(stream(), media_type="text/plain")