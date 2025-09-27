from agent_config import AGENT_MODELS
from clients.openrouter_client import call_model
from utils.logger import save_agent_output
import json

SYSTEM_PROMPT = """
You are Booster's Approval Agent.

Your job is to read a review response from the Reviewer agent and determine whether the plan was approved.

You must return only one of the following two responses in strict JSON format:

1. If approved:
{ "status": "ok" }

2. If rejected:
{ "status": "reject", "reason": "reason here..." }

Rules:
- If the review includes: "✅ Plan Validation", "Plan is valid", or "Status: 'ok'" → it's approved ✅
- If review includes: "reject", or critical flaws → it's rejected ❌
- Do not infer. Look at the review content literally.
- Respond only with JSON. No extra explanations. No markdown.
"""

def check_approval(review_text: str) -> dict:
    result = call_model(
        prompt=review_text,
        model=AGENT_MODELS["reviewer"], # You can dedicate a lightweight model if needed
        system_message=SYSTEM_PROMPT
    )

    save_agent_output("approval_decision", result, model_used=AGENT_MODELS["reviewer"])

    try:
        result_obj = json.loads(result)
        return result_obj
    except Exception:
        return {"status": "reject", "reason": "Invalid JSON format from approval agent."}