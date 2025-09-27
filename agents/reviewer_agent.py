import json
from agent_config import AGENT_MODELS
from clients.openrouter_client import call_model
from utils.logger import save_agent_output

SYSTEM_PROMPT = """
You are Booster's Reviewer Agent.

You MUST review a JSON step plan for logical correctness **before it executes**.

✅ Allowed actions:
- read_file
- write_file / create_file
- create_directory
- modify_code
- delete_file
- move_file
- run_tests
- create_flutter_project

---

🔥 YOUR GOAL:
- Detect logical or technical flaws early
- Block steps that will fail (wrong path, no read_file before modify_code, etc.)
---

🟢 Return 'ok' if:
- All steps are valid in order
- Paths are formatted consistently (**forward slashes** only: lib/main.dart)
- Files are read before they are modified
- Directories are created before files are written inside them
- No invalid assumptions are made (like home: Scaffold() always being present)

🛑 Return 'reject' if:
- Any step would fail
- File paths are incorrect/OS-incompatible
- Instruction attempts to modify without read
- Any ambiguity or unsafe assumption

💡 Add a clear explanation for rejection and constructive **suggestions** for FixerAgent.

Reminder: 
✅ If the plan is valid AS-IS, return status: 'ok' with confirmation:
"✅ Plan Validation Results: ..."
"""

def review_plan(plan, structure_map):
    prompt = f"""
Plan:
{json.dumps(plan, indent=2)}

Project Structure:
{json.dumps(structure_map, indent=2)}
"""

    response = call_model(prompt, model=AGENT_MODELS["reviewer"], system_message=SYSTEM_PROMPT)
    # save_agent_output("review_feedback_1", review_text, ext="txt", model_used=AGENT_MODELS["reviewer"])
    save_agent_output("review_feedback", response, ext="txt", model_used=AGENT_MODELS["reviewer"])

    # 💡 Detect approval intelligently
    if response.strip().lower().startswith("✅") or "plan is valid" in response.lower():
        return {"status": "ok", "reason": response}

    return {"status": "reject", "reason": response}