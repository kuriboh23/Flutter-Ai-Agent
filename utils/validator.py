import os

def is_flutter_project(project_path: str) -> bool:
    """
    Verify if a given directory is a valid Flutter project root.
    """
    required = {
        "pubspec.yaml": "file",
        "lib/main.dart": "file",
        ".metadata": "file",
        ".dart_tool": "dir",
        "android": "dir",
        "ios": "dir"
    }

    print("[Debug] Checking:", os.path.abspath(project_path))
    for relative_path, expected_type in required.items():
        absolute_path = os.path.join(project_path, relative_path)
        if expected_type == "file":
            if not os.path.isfile(absolute_path):
                print(f"[🧯] Missing FILE: {absolute_path}")
                return False
        elif expected_type == "dir":
            if not os.path.isdir(absolute_path):
                print(f"[🧯] Missing DIR: {absolute_path}")
                return False

    return True