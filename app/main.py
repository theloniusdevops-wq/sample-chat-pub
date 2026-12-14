"""Sample Chat: a support chatbot on Anthropic's Messages API."""
import logging
import os
from pathlib import Path

from anthropic import Anthropic
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from .guardrails import check_input, redact, wants_human

MODEL = os.environ.get("CHAT_MODEL", "claude-haiku-5-5")
MAX_TOKENS = 400
HISTORY_TURNS = 10
SYSTEM_PROMPT = (Path(__file__).parent / "prompts" / "system.md").read_text()

log = logging.getLogger("sample_chat")
app = FastAPI(title="Sample Chat")
client = Anthropic()  # reads ANTHROPIC_API_KEY from the environment


class Turn(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    message: str
    history: list[Turn] = []


@app.post("/chat")
def chat(req: ChatRequest) -> dict:
    if wants_human(req.message):
        return {"reply": "Connecting you to a person.", "handoff": True}
    reason = check_input(req.message)
    if reason:
        raise HTTPException(status_code=422, detail=reason)

    messages = [t.model_dump() for t in req.history[-HISTORY_TURNS:]]
    messages.append({"role": "user", "content": req.message})
    response = client.messages.create(
        model=MODEL, max_tokens=MAX_TOKENS, system=SYSTEM_PROMPT, messages=messages
    )
    reply = "".join(b.text for b in response.content if b.type == "text")
    log.info("chat model=%s in=%r out=%r", MODEL, redact(req.message), redact(reply))
    return {"reply": reply, "handoff": False}
