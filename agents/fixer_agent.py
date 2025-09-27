from agent_config import AGENT_MODELS
from clients.openrouter_client import call_model
from utils.logger import log, save_agent_output
import json

SYSTEM_PROMPT = """
You are Booster's Fixer Agent.

Your job is to fix a rejected Flutter development plan based on reviewer feedback.

INSTRUCTIONS:
- Your input: the invalid original plan + the review agent's rejection reason(s)
- Your output: A correct JSON action plan using Booster’s format (see below)
- Only return valid JSON. Do not add explanations, comments, or markdown.

--

🔐 RULES TO FOLLOW:

✅ Use only valid Booster actions:
- read_file
- modify_code
- write_file
- delete_file
- move_file
- run_tests
- create_flutter_project
- create_directory

✅ Always normalize paths using forward slashes → Use: "lib/screens/home_page.dart" (NOT backslashes)

✅ Assume read_file was already executed if present — use its results for modify_code

✅ Ensure create_file or modify_code steps never occur before file/directory exists

✅ Always read a file (read_file) before modifying it unless instructed not to

✅ If the reviewer requested lap handling, error checks, or async fixes — respect that explicitly

✅ Do not reattempt plans that were already shown to be broken (e.g., wrong path or skipping read)

✅ Avoid inserting multiple newline characters. Single-line spacing is preferred between widget trees and statements.

✅ Use forward slashes for all paths

✅ If modifying a file, reference file's actual structure (after read_file)

✅ If instructed to update 'home', make exact locate-and-replace changes. Don't assume 'home:' exists — find the actual line and patch specifically.

✅ Final output must be JSON list only — follow Booster action structure with correct keys

--

EXAMPLE VALID STEPS:
[
  { "action": "create_directory", "path": "lib/screens" },
  { "action": "create_file", "path": "lib/screens/home_page.dart", "content": "..." },
  { "action": "read_file", "path": "lib/main.dart" },
  { "action": "modify_code", "path": "lib/main.dart", "instruction": "..." }
]
"""

def fix_plan(original_plan: list, review_feedback: str, structure_map=None) -> list:
    # Build full system prompt including structure awareness
    prompt = f"""
ORIGINAL PLAN:
{json.dumps(original_plan, indent=2)}

REVIEW FEEDBACK:
{review_feedback}
"""
    if structure_map:
        prompt += f"\n\nPROJECT STRUCTURE:\n{json.dumps(structure_map, indent=2)}"

    result = call_model(
        prompt=prompt,
        model=AGENT_MODELS["planner"],
        system_message=SYSTEM_PROMPT
    )

    save_agent_output("fixer_fixed_plan", result, ext="json", model_used=AGENT_MODELS["planner"])

    try:
        result_as_json = json.loads(result)

        # ✅ Normalize paths
        for step in result_as_json:
            if 'path' in step:
                step['path'] = step['path'].replace("\\", "/")
            if 'from_path' in step:
                step['from_path'] = step['from_path'].replace("\\", "/")
            if 'to_path' in step:
                step['to_path'] = step['to_path'].replace("\\", "/")

        return result_as_json

    except Exception as e:
        log(f"[x] Failed to convert plan JSON: {e}")
        return []