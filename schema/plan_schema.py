import jsonschema

plan_step_schema = {
    "type": "object",
    "required": ["action"],
    "properties": {
        "action": {"type": "string"},
        "path": {"type": "string"},
        "from_path": {"type": "string"},
        "to_path": {"type": "string"},
        "content": {"type": "string"},
        "command": {"type": "string"},
        "instruction": {"type": "string"}
    }
}

def validate_step(step: dict) -> bool:
    try:
        jsonschema.validate(instance=step, schema=plan_step_schema)
        return True
    except jsonschema.ValidationError as err:
        print(f"[!] Step validation failed: {err.message}")
        return False