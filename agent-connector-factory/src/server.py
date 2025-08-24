from fastapi import FastAPI
from pydantic import BaseModel
from agents.sample_agent.agent import get_agent_response

app = FastAPI(title="Agent & Connector Factory", version="0.1.0")

class PromptIn(BaseModel):
    user_id: str | None = None
    text: str

@app.post("/agent/invoke")
def invoke(p: PromptIn):
    reply = get_agent_response(p.text, user_id=p.user_id)
    return {"reply": reply}

@app.get("/health")
def health():
    return {"status": "ok"}
