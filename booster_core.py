import json
import os

from agents.interpreter_agent import interpret_intent
from agents.planner_agent import plan_actions
from agents.reviewer_agent import review_plan
from agents.fixer_agent import fix_plan
from agents.approval_agent import check_approval
from agents.code_modifier_agent import apply_code_modification
from agents.context import BoosterContext

from executor.context_manager import ContextManager
from executor.json_execution_loop import execute_json_plan
from tools.project_scanner import scan_project_structure
from utils.logger import log

def run_planning_loop(task_text, structure_map) -> list:
    attempts = 0
    MAX_REVISIONS = 3

    plan = plan_actions(task_text, structure_map)
    log("[🔎] Running plan review...")
    review = review_plan(plan, structure_map)
    approval = check_approval(review.get("reason", ""))

    if approval["status"] == "ok":
        log("✅ Plan approved by approval agent — skipping Fixer.")
        confirm = input("🚀 Execute this plan? (y/n): ").strip().lower()
        return plan if confirm == "y" else []

    while approval["status"] == "reject" and attempts < MAX_REVISIONS:
        attempts += 1
        reason = approval.get("reason", "unknown")
        log(f"❌ Reviewer rejected plan (Attempt {attempts}):")
        print(f"\n💡 Reason:\n{reason}\n")
        print("🔧 Fixing...")

        plan = fix_plan(plan, reason, structure_map=structure_map)
        if not plan:
            log("[x] FixerAgent returned empty plan.")
            break

        review = review_plan(plan, structure_map)
        approval = check_approval(review.get("reason", ""))

        if approval["status"] == "ok":
            log("✅ Fixed plan approved by Reviewer.")
            confirm = input("🚀 Execute this FIXED plan? (y/n): ").strip().lower()
            return plan if confirm == "y" else []

    log("🛑 Plan not approved after all fix attempts.")
    return []

def booster_pipeline(user_input, structure_map, booster_context: BoosterContext):
    project_path = booster_context.get("project_path", "")
    if not project_path:
        log("❌ Project path not found!")
        return {"error": "no project path"}

    log("[📦] Scanning project...")
    structure_map = scan_project_structure(project_path)

    log("[🤖] Interpreting task...")
    interpreted = interpret_intent(user_input, structure_map)

    log("[🧠] Planning...")
    plan = run_planning_loop(interpreted, structure_map)

    if not plan:
        return {"status": "rejected", "reason": "User declined plan or Fixer failed."}

    log("[⚙️] Executing steps...")
    for idx, step in enumerate(plan):
        action = step.get("action")
        log(f"[STEP {idx + 1}] {action}")

        if action == "modify_code":
            file_path = os.path.join(project_path, step["path"])
            instruction = step["instruction"]
            original = booster_context.get("last_read_content", "")
            if not original:
                log("⚠️ Skipping modify_code — no code content.")
                continue

            result = apply_code_modification(file_path, instruction, original)
            if result.get("status") == "success":
                scan_project_structure(project_path)
                booster_context.update("last_read_file", file_path)
                booster_context.update("last_read_content", "")
            continue

        # 🚀 Now pass full context and step index
        execute_json_plan([step], booster_context, base_index=idx)

        if action in ["write_file", "move_file", "delete_file", "create_file"]:
            scan_project_structure(project_path)

    log("[💾] Saving updated context...")
    ContextManager().save_context(booster_context.as_dict())

    return {"status": "done"}