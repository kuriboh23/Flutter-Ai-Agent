# json_loader.py

import json
from rich import print

def load_json_pretty(path: str) -> dict:
    try:
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        print_json(data)
        return data
    except Exception as e:
        print(f"[!] Failed loading {path}: {e}")
        return {}

def print_json(data: dict):
    from rich.pretty import pprint
    pprint(data)