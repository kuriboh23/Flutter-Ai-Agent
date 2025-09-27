# terminal_exec.py

import subprocess
from config import COMMAND_TIMEOUT_SECONDS
from utils.logger import log
import os

class TerminalExecutor:

    def run_command(self, command: str, cwd: str = None) -> dict:
        try:
            working_dir = cwd if cwd else os.getcwd()
            log(f"[$] Running command: {command} in {working_dir}")
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=COMMAND_TIMEOUT_SECONDS,
                cwd=working_dir  # 👈 THIS IS THE FIX
            )
            if result.returncode == 0:
                output = result.stdout.strip()
                log("[+] Command executed successfully")
                return {"status": "success", "output": output}
            else:
                error = result.stderr.strip()
                log(f"[!] Command failed: {error}")
                return {"status": "error", "message": error}
        except subprocess.TimeoutExpired:
            log("[x] Command timed out")
            return {"status": "timeout", "message": "Command timed out"}
        except Exception as e:
            log(f"[!] Terminal error: {str(e)}")
            return {"status": "error", "message": str(e)}