import os
import shutil
from utils.logger import log

class FileManager:
    def write_file(self, filepath: str, content: str) -> dict:
        try:
            os.makedirs(os.path.dirname(filepath), exist_ok=True)
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            log(f"[+] File written: {filepath}")
            return {"status": "success", "path": filepath}
        except Exception as e:
            return {"status": "error", "message": str(e)}

    def read_file(self, filepath: str) -> dict:
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            return {"status": "success", "content": content}
        except Exception as e:
            return {"status": "error", "message": str(e)}

    def delete_file(self, filepath: str) -> dict:
        try:
            os.remove(filepath)
            log(f"[🗑] Deleted file: {filepath}")
            return {"status": "success"}
        except Exception as e:
            return {"status": "error", "message": str(e)}

    def move_file(self, from_path: str, to_path: str) -> dict:
        try:
            os.makedirs(os.path.dirname(to_path), exist_ok=True)
            shutil.move(from_path, to_path)
            log(f"[📂] Moved file from {from_path} to {to_path}")
            return {"status": "success"}
        except Exception as e:
            return {"status": "error", "message": str(e)}