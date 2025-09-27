import os
import json
from datetime import datetime

def log(message: str):
    timestamp = datetime.now().strftime('%H:%M:%S')
    print(f"[{timestamp}] {message}")

def save_agent_output(agent_name: str, content: str, ext="txt", model_used: str = None):
    if content is None:
        log(f"[🚫] No output to save for {agent_name}. Skipping file save.")
        return

    timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
    
    # ✨ Split agent type (e.g., "planner_plan" → "planner")
    folder = agent_name.split("_")[0].lower()
    base_dir = os.path.join(".booster", "agents_output", folder)
    os.makedirs(base_dir, exist_ok=True)

    safe_name = agent_name.replace(" ", "_").lower()
    base_filename = f"{safe_name}_{timestamp}"
    data_filename = f"{base_filename}.{ext}"
    meta_filename = f"{base_filename}.meta.json"

    try:
        # ✅ Save agent output
        with open(os.path.join(base_dir, data_filename), "w", encoding="utf-8") as f:
            f.write(content)

        # ✅ Save meta info (e.g. model used)
        if model_used:
            with open(os.path.join(base_dir, meta_filename), "w", encoding="utf-8") as fmeta:
                json.dump({"model_used": model_used}, fmeta, indent=2)

        log(f"[💾] Saved {agent_name} output → {folder}/{data_filename}")
    except Exception as e:
        log(f"[x] Failed to save agent output [{agent_name}]: {e}")

import os
import difflib

def save_diff_and_html(file_path: str, original_code: str, updated_code: str, diff_text: str):
    try:
        relative_path = file_path.replace("\\", "/").replace("/", "_")  # e.g. lib_main.dart
        diff_dir = os.path.join(".booster", "diffs")
        os.makedirs(diff_dir, exist_ok=True)

        # 💾 Save .diff
        diff_filename = f"{relative_path}.diff"
        diff_path = os.path.join(diff_dir, diff_filename)
        with open(diff_path, "w", encoding="utf-8") as f:
            f.write(diff_text)

        # 💾 Save HTML version
        html_filename = f"{relative_path}.html"
        html_path = os.path.join(diff_dir, html_filename)

        html_diff = difflib.HtmlDiff().make_file(
            original_code.splitlines(),
            updated_code.splitlines(),
            fromdesc="Original",
            todesc="Modified",
            context=True,
            numlines=5
        )

        with open(html_path, "w", encoding="utf-8") as f:
            f.write(html_diff)

        log(f"[💾] Saved diff: {diff_path}")
        log(f"[🌐] Saved HTML: {html_path}")

    except Exception as e:
        log(f"[x] Error while saving diff files: {str(e)}")