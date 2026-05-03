"""
api_server.py — FastAPI server for the iOS Shortcut to call.

The iOS Shortcut POSTs {"transcript": "..."} and gets back {"mode": "...", "response": "..."}.

Run with:
  uvicorn api_server:app --host 0.0.0.0 --port 8000

Then from iOS Shortcut: POST http://<your-mac-local-ip>:8000/talk
"""

import os
import anthropic
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dispatcher import dispatch
from executor import execute
from logger import append_interaction

app = FastAPI(title="Talk to MyOS")
_client: anthropic.Anthropic | None = None


def get_client() -> anthropic.Anthropic:
    global _client
    if _client is None:
        api_key = os.environ.get("ANTHROPIC_API_KEY")
        if not api_key:
            raise RuntimeError("ANTHROPIC_API_KEY not set")
        _client = anthropic.Anthropic(api_key=api_key)
    return _client


class TalkRequest(BaseModel):
    transcript: str


class TalkResponse(BaseModel):
    mode: str
    response: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/talk", response_model=TalkResponse)
def talk(req: TalkRequest):
    if not req.transcript.strip():
        raise HTTPException(status_code=400, detail="transcript is empty")

    client = get_client()

    mode = dispatch(req.transcript, client)
    response = execute(req.transcript, mode, client)
    append_interaction(req.transcript, mode, response)

    return TalkResponse(mode=mode, response=response)
