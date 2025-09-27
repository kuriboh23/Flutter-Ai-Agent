from clients.openrouter_client import call_model
from utils.logger import log, save_agent_output, save_diff_and_html
from utils.show_diff import show_diff
from agent_config import AGENT_MODELS
import difflib
import os

def apply_code_modification(file_path: str, instruction: str, original_code: str) -> dict:
    if not original_code.strip():
        log("[x] Booster received empty code to modify.")
        return {"status": "error", "message": "Original code is empty — cannot modify."}

    # 🔧 Strong instruction with “DO NOT leave code unchanged”
    prompt = f"""
You are a professional Dart developer. Apply the modification instruction below to the provided code:

⚠️ IMPORTANT — DO NOT return the same file!
- You must apply the change requested
- Rewrite the full file
- Return only raw Dart, no markdown, no explanation

File path: {file_path}

🧠 INSTRUCTION:
{instruction}

📝 ORIGINAL:
{original_code}
"""
    # 🧠 Call the agent
    result = call_model(prompt, model=AGENT_MODELS["code_modifier"])
    save_agent_output("code_modifier", result, ext="dart", model_used=AGENT_MODELS["code_modifier"])

    if not result:
        log("[x] No response received from code modifier.")
        return {"status": "error", "message": "No result from model"}

    updated_code = result.strip()

    # 🧪 Compare result with input
    if updated_code == original_code:
        log("[⚠️] Booster detected no changes made by LLM.")
        diff = show_diff(original_code, updated_code, path=file_path)
        print("🧾 DIFF (noop):")
        print(diff)
        return {
            "status": "noop",
            "message": "Model returned identical code. No modifications applied."
        }

    # 🔍 Heuristic check for expected effect
    expected_keywords = ["HomePage", "MaterialApp", "import 'screens/"]
    if not any(kw in updated_code for kw in expected_keywords):
        log("[⚠️] Possible issue: expected keywords not found in modified code.")

    # 📖 Print diff before writing
    diff = show_diff(original_code, updated_code, path=file_path)
    # print("\n🧾 Code Diff Preview:\n")
    # print(diff)

    # 🧾 Save diff to .booster/diffs/
    try:
        save_diff_and_html(file_path, original_code, updated_code, diff)
        log(f"[👁️] Open the HTML file in a browser to review changes visually.")

    except Exception as e:
        log(f"[x] Failed to save diff or HTML: {e}")  

    # ✅ Approval
    confirm = input("\n✅ Apply this modified code? (y/n): ").strip().lower()
    if confirm != "y":
        log("🛑 User declined to apply code modifications.")
        return {"status": "cancelled", "message": "Modification not saved."}

    if updated_code == original_code:
        log("[⚠️] Code unchanged. This might be a bad modify_code instruction or LLM failure.")
        return {"status": "noop", "message": "Code unchanged"}

    # 💾 Write the new code
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(updated_code)
        log(f"[✏️] File updated: {file_path}")
        return {
            "status": "success",
            "path": file_path,
            "instruction": instruction
        }
    except Exception as e:
        log(f"[x] Failed to save modified file: {e}")
        return {"status": "error", "message": str(e)}