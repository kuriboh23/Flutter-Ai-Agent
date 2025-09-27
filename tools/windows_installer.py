# windows_installer.py

import shutil
import os
import subprocess
from config import BOOSTER_PATH
from utils.logger import log

def move_to_booster(exe_path: str) -> dict:
    try:
        os.makedirs(BOOSTER_PATH, exist_ok=True)
        target_path = os.path.join(BOOSTER_PATH, "booster.exe")
        shutil.copy2(exe_path, target_path)
        log("[+] booster.exe moved to C:\\Booster")
        return {"status": "success", "path": target_path}
    except Exception as e:
        return {"status": "error", "message": str(e)}

def ensure_path_added() -> dict:
    try:
        current_path = os.environ['PATH']
        if BOOSTER_PATH in current_path:
            log("[✓] C:\\Booster already in PATH")
            return {"status": "ok"}

        # Use setx to add permanently (requires admin!)
        cmd = f'setx PATH "{current_path};{BOOSTER_PATH}"'
        subprocess.run(cmd, shell=True)
        log("[+] C:\\Booster appended to PATH")
        return {"status": "success"}
    except Exception as e:
        return {"status": "error", "message": str(e)}