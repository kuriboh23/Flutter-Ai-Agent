from booster_core import booster_pipeline
from tools.flutter_builder import FlutterBuilder
from tools.project_scanner import scan_project_structure
from executor.context_manager import ContextManager
from agents.context import BoosterContext
from utils.logger import log
from utils.validator import is_flutter_project
import sys
import os

if __name__ == "__main__":
    ctx_raw = ContextManager().load_context()
    context = BoosterContext()
    context.state.update(ctx_raw)

    # Recovery: no project found or folder deleted
    project_path = context.get("project_path", "")
    booster_dir = os.path.join(project_path, ".booster")

    if not project_path or not os.path.exists(booster_dir) or not is_flutter_project(project_path):
        current = os.getcwd()
        if is_flutter_project(current):
            log(f"[🧠] Found Flutter project at: {current}")
            structure_map = scan_project_structure(current)
            context.update("project_path", current)
            ContextManager().save_context(context.as_dict())
        else:
            log("❌ No valid Flutter project found.")
            create_new = input("🆕 Do you want to create a new Flutter project here? (y/n): ").strip().lower()
            
            if create_new == "y":
                project_name = input("📦 Enter project name (no spaces): ").strip().replace(" ", "_")

                # ✅ Create using FlutterBuilder
                builder = FlutterBuilder(base_dir=".")
                result = builder.create_flutter_project(project_name)

                if result.get("status") == "success":
                    new_path = os.path.abspath(result["path"])
                    log(f"[🚀] New Flutter project created at: {new_path}")
                    structure_map = scan_project_structure(new_path)
                    context.update("project_path", new_path)
                    ContextManager().save_context(context.as_dict())
                else:
                    log(f"❌ Failed to create project: {result.get('message')}")
                    sys.exit(1)
            else:
                log("⛔ Exiting. No project to work with.")
                sys.exit(1)


    # ✅ Start loop for multi-task chat
    print("🤖 Booster is ready. Type 'exit' or 'quit' to stop.\n")

while True:
    user_input = input("🛠️  What should I do? > ").strip()
    if user_input.lower() in ["exit", "quit"]:
        print("👋 Exiting Booster.")
        break

    structure_map = scan_project_structure(project_path)
    result = booster_pipeline(user_input, structure_map, context)

    if result.get("status") == "rejected":
        print("\n❌ Booster rejected the plan.")
        print("💡 Reason:")
        print(result.get("reason"))
        print("🛑 Nothing was changed.")

        # Option to retry from scratch
        ask = input("\n🔁 Want to give a new prompt? (y/n): ").strip().lower()
        if ask != "y":
            print("🧘 Skipping. Waiting for input...")
    elif result.get("status") == "done":
        print("✅ Done! You can enter another task.")
    else:
        print("⚠️ Something unexpected happened:", result)