import os
from executor.step_router import route_step
from executor.context_manager import ContextManager
from utils.logger import log
from tools.project_scanner import scan_project_structure
from agents.context import BoosterContext

def execute_json_plan(step_plan: list, booster_context: BoosterContext, base_index: int = 0):
    for index, step in enumerate(step_plan):
        action = step.get("action")
        path = step.get("path", "")

        step_number = base_index + index + 1
        step_log = {
            "step": step_number,
            "action": action,
            "path": path,
        }

        # 🧠 Ensure read_file content exists before modify_code
        if action == "modify_code":
            last_file = booster_context.get("last_read_file")
            if not last_file or last_file != path:
                log(f"[🧠] Auto-reading {path} before modify_code...")
                read_result = route_step({"action": "read_file", "path": path}, booster_context.state)

                if read_result.get("status") == "success":
                    booster_context.update("last_read_file", path)
                    booster_context.update("last_read_content", read_result["content"])
                    log("[+] File content loaded and stored.")
                else:
                    log(f"[x] Failed to auto-read {path}. Skipping modify_code.")
                    step_log["status"] = "skipped"
                    step_log["reason"] = "Auto-read failed"
                    booster_context["execution_log"].append(step_log)
                    continue

        log(f"🔁 [STEP {step_number}] Executing: {action}")
        result = route_step(step, booster_context.state)

        # ✅ Global log result for all step types
        step_log["result"] = result

        # 🧠 Additional live context updates
        if action == "read_file" and "content" in result:
            booster_context.update("last_read_file", path)
            booster_context.update("last_read_content", result["content"])

        if action == "create_flutter_project" and result.get("status") == "success":
            booster_context.update("project_path", os.path.abspath(result["path"]))

        if "observation" in result:
            booster_context.update("last_observation", result["observation"])

        if action in ["write_file", "modify_code", "create_file", "create_directory"]:
            project_path = booster_context.get("project_path", "")
            if project_path:
                try:
                    log(f"[📦] Scanning project after {action}...")
                    scan_project_structure(project_path)
                    log("[✅] Project structure updated successfully.")
                except Exception as e:
                    log(f"[x] Project scan failed: {e}")

        # ✅ Always log the step (success, no-op, or skip)
        booster_context["execution_log"].append(step_log)
        print("-" * 40)

    log("✅ Booster Task Complete.")
    ContextManager().save_context(booster_context.as_dict())