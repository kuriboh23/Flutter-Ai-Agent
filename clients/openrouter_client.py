import requests
import time
from config import OPENROUTER_API_KEY, OPENROUTER_API_URL
from utils.logger import log
from agent_config import AGENT_MODELS  # ✅ Needed for fallback

MAX_RETRIES = 3
RETRY_DELAY_SECONDS = 5

# ✅🔥 Model fallback mapping (primary → backup)
FALLBACK_MODELS = {
    "x-ai/grok-4-fast:free": "qwen/qwen3-coder:free",
    "nvidia/nemotron-nano-9b-v2:free": "deepseek/deepseek-chat-v3.1:free"
}

def call_model(prompt: str, model: str, system_message: str = "You are a helpful assistant.") -> str:
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_message},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7
    }

    for attempt in range(MAX_RETRIES):
        try:
            res = requests.post(OPENROUTER_API_URL, json=payload, headers=headers)
            if res.status_code == 429:
                log(f"[RETRY {attempt + 1}] 429 Rate Limit. Retrying in {RETRY_DELAY_SECONDS}s...")
                time.sleep(RETRY_DELAY_SECONDS)
                continue
            res.raise_for_status()
            message = res.json()["choices"][0]["message"]["content"]
            return message.strip()
        except Exception as e:
            log(f"[⚠️] Error calling {model} (Attempt {attempt + 1}): {e}")
            time.sleep(RETRY_DELAY_SECONDS)

    # 🔁 Retry failed — now try fallback model
    fallback = FALLBACK_MODELS.get(model)
    if fallback:
        log(f"[↪️] Switching to fallback model: {fallback}")
        return call_model(prompt, model=fallback, system_message=system_message)

    log(f"[x] call_model() failed. No fallback or final retry reached.")
    return None