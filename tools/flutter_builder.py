# flutter_builder.py

import os
from tools.terminal_exec import TerminalExecutor
from utils.logger import log

class FlutterBuilder:
    def __init__(self, base_dir="."):
        self.base_dir = base_dir
        self.executor = TerminalExecutor()

    def create_flutter_project(self, name: str) -> dict:
        project_path = os.path.join(self.base_dir, name)
        if os.path.exists(project_path):
            log(f"[i] Project already exists: {project_path}")
            return {"status": "exists", "path": project_path}

        full_cmd = f'flutter create {project_path}'  # Use full path here
        result = self.executor.run_command(full_cmd)

        if result['status'] == 'success':
            log(f"[+] Flutter project created: {project_path}")
            return {"status": "success", "path": project_path}  # Return full path

        return result

    def build_windows(self, project_path: str):
        build_cmd = f'cd {project_path} && flutter build windows'
        return self.executor.run_command(build_cmd)