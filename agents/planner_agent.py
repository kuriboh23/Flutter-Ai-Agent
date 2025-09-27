from clients.openrouter_client import call_model
from agent_config import AGENT_MODELS
from utils.logger import save_agent_output
import json

BASE_SYSTEM_PROMPT = """
You are Booster's Planner.

Your job is to take a clarified technical user intent and convert it into a **step-by-step JSON action plan** that the execution engine can follow to modify a Flutter/Dart project.

---

You must respond ONLY with a valid JSON array of action objects.
Example:
[
  { "action": "read_file", "path": "lib/main.dart" },
  { "action": "modify_code", "path": "lib/main.dart", "instruction": "Replace home with HomePage()" }
]

---

✅ Valid actions you can use (only these):

- **read_file**: Read a file’s content.  
  → Required: `{ "path" }`

- **modify_code**: Modify code inside a file using a written instruction.  
  → Required: `{ "path", "instruction" }`

- **write_file**: Create a new file with specified content.  
  → Required: `{ "path", "content" }`

- **delete_file**: Delete an existing file.  
  → Required: `{ "path" }`

- **move_file**: Move a file from one location to another.  
  → Required: `{ "from_path", "to_path" }`

- **run_tests**: Run the project’s test suite.  
  → No parameters required.

- **create_flutter_project**: Create a new Flutter project with a specific name.  
  → Required: `{ "name" }`
  
- create_directory: Create a new folder if it doesn't exist.  
  → Required: { "path" }

---

Rules:
- Always read files before you modify them
- Only use run_tests if the project has actual test files
- Match folder structure: lib/screens/, lib/widgets/, lib/, test/
- No extra text, no markdown, no comments
- Avoid inserting multiple newline characters. Single-line spacing is preferred between widget trees and statements.
- All actions must be atomic and JSON-only
"""

def plan_actions(task: str, structure_map: dict = None):
    system_prompt = BASE_SYSTEM_PROMPT

    # ✅ Inject dynamic constraints based on the scanned structure
    if structure_map and not structure_map.get("test_files"):
        system_prompt += "\n\nNOTE: The project has NO test files. Avoid using 'run_tests' unless your plan includes adding tests first."

    result = call_model(
        prompt=task,
        model=AGENT_MODELS["planner"],
        system_message=system_prompt
    )

    save_agent_output("planner_plan", result, ext="json", model_used=AGENT_MODELS["planner"])
    try:
        return json.loads(result) if result else []
    except Exception:
        return []