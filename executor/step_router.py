import os
from tools.file_manager import FileManager
from tools.flutter_builder import FlutterBuilder
from tools.terminal_exec import TerminalExecutor
from tools.project_scanner import scan_project_structure
from agents.code_modifier_agent import apply_code_modification
from utils.logger import log

file_tool = FileManager()
shell_tool = TerminalExecutor()
builder = FlutterBuilder()

def route_step(step: dict, context: dict) -> dict:
    action = step.get("action")
    project_path = context.get("project_path", "")

    if action == "write_file" or action == "create_file":
        full_path = os.path.join(project_path, step["path"].replace("\\", "/"))
        if not os.path.exists(full_path):
            log(f"[🆕] File created: {full_path}")
        else:
            log(f"[✏️] File overwritten: {full_path}")
        return file_tool.write_file(full_path, step["content"])

    elif action == "create_directory":
        full_path = os.path.join(project_path, step["path"].replace("\\", "/"))
        try:
            os.makedirs(full_path, exist_ok=True)
            log(f"[📁] Created directory: {full_path}")
            return {"status": "success", "path": full_path}
        except Exception as e:
            log(f"[x] Failed to create directory: {e}")
            return {"status": "error", "message": str(e)}

    elif action == "read_file":
        full_path = os.path.join(project_path, step["path"].replace("\\", "/"))
        return file_tool.read_file(full_path)

    elif action == "delete_file":
        full_path = os.path.join(project_path, step["path"].replace("\\", "/"))
        return file_tool.delete_file(full_path)

    elif action == "move_file":
        from_path = os.path.join(project_path, step["from_path"].replace("\\", "/"))
        to_path = os.path.join(project_path, step["to_path"].replace("\\", "/"))
        return file_tool.move_file(from_path, to_path)

    elif action == "create_flutter_project":
        result = builder.create_flutter_project(step["name"])
        if result["status"] == "success":
            context["project_path"] = os.path.abspath(result["path"])
            log(f"[🚀] New Flutter project created: {result['path']}")
        return result

    elif action == "run_tests":
        log("[🧪] Running Flutter tests...")
        return shell_tool.run_command("flutter test", cwd=project_path)

    elif action == "modify_code":
        path = os.path.join(project_path, step["path"].replace("\\", "/"))
        instruction = step["instruction"]
        original_code = context.get("last_read_content", "")

        if not original_code:
            log("[⚠️] Can't modify — no original code content found.")
            return {"status": "error", "message": "No original code loaded to modify"}

        result = apply_code_modification(path, instruction, original_code)
        if result.get("status") == "success":
            log(f"[✏️] Code modified: {path}")
            return {"status": "success", "path": path}
        else:
            log(f"[x] Code modification failed: {result.get('message')}")
            return result

    elif action == "scan_project":
        return scan_project_structure(project_path)

    return {"status": "error", "message": f"Unknown action: {action}"}