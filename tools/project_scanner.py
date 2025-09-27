import os
import re
import json
from utils.logger import log

def scan_project_structure(project_path: str) -> dict:
    booster_dir = os.path.join(project_path, ".booster")
    os.makedirs(booster_dir, exist_ok=True)

    lib_path = os.path.join(project_path, "lib")
    test_path = os.path.join(project_path, "test")

    widget_pattern = re.compile(r'class (\w+) extends (StatelessWidget|StatefulWidget)')

    widget_map = {}
    files = []
    test_files = []

    # 📁 Scan lib/
    if os.path.isdir(lib_path):
        for root, _, filenames in os.walk(lib_path):
            for f in filenames:
                if f.endswith(".dart"):
                    full_path = os.path.join(root, f)
                    relative = os.path.relpath(full_path, project_path).replace("\\", "/")
                    files.append(relative)

                    try:
                        with open(full_path, 'r', encoding='utf-8') as file:
                            content = file.read()
                            matches = widget_pattern.findall(content)
                            for match in matches:
                                widget_name = match[0]
                                widget_map[widget_name] = relative
                    except Exception as e:
                        log(f"[x] Failed reading file: {relative} → {str(e)}")

    # ✅ Scan test/
    if os.path.isdir(test_path):
        for root, _, filenames in os.walk(test_path):
            for f in filenames:
                if f.endswith("_test.dart"):
                    full_path = os.path.join(root, f)
                    relative = os.path.relpath(full_path, project_path).replace("\\", "/")
                    test_files.append(relative)

    # ✅ Save
    structure = {
        "files": sorted(files),
        "widgets": widget_map,
        "test_files": sorted(test_files)
    }

    output_path = os.path.join(booster_dir, "project_map.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(structure, f, indent=2)

    log(f"[📦] Project structure saved to: {output_path}")
    return structure