import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import OpenAI

app = FastAPI(title="ZAKON AI")

class ChatRequest(BaseModel):
    message: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/chat")
def chat(data: ChatRequest):
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        raise HTTPException(500, "API key not configured")

    try:
        client = OpenAI(api_key=key)
        response = client.responses.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
            instructions="Ты ЗАКОН AI — помощник по законодательству РФ. Отвечай понятно, осторожно и не выдумывай нормы закона.",
            input=data.message
        )
        return {"reply": response.output_text}
    except Exception:
        raise HTTPException(500, "AI service error")
