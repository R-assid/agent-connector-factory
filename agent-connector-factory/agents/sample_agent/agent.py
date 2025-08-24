import os, yaml
from typing import Optional
from langchain.chat_models import init_chat_model

CONFIG_PATH = os.path.join(os.path.dirname(__file__), "../../configs/agent.yaml")

def load_config():
    with open(os.path.abspath(CONFIG_PATH), "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def get_agent_response(text: str, user_id: Optional[str] = None) -> str:
    cfg = load_config()
    # OpenAI Enterprise model name configurable; placeholder here
    model_name = cfg.get("model", "gpt-4o-mini")
    system_prompt = cfg.get("system_prompt", "You are a helpful internal agent.")
    model = init_chat_model(model_name)
    msgs = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": text},
    ]
    res = model.invoke(msgs)
    return res.content if hasattr(res, "content") else str(res)
