# context_manager.py

import os
import json
from utils.logger import log

DEFAULT_CONTEXT_PATH = ".booster/project_state.json"

class ContextManager:
    def __init__(self, context_file=DEFAULT_CONTEXT_PATH):
        self.context_file = context_file
        os.makedirs(os.path.dirname(self.context_file), exist_ok=True)

    def load_context(self) -> dict:
        if os.path.exists(self.context_file):
            with open(self.context_file, 'r', encoding='utf-8') as f:
                context = json.load(f)
                log("[🧠] Context loaded.")
                return context
        else:
            return {}

    def save_context(self, context: dict):
        with open(self.context_file, 'w', encoding='utf-8') as f:
            json.dump(context, f, indent=2)
            log("[💾] Context saved.")