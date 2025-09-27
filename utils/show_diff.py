import difflib

def show_diff(before: str, after: str, path='(file)') -> str:
    before_lines = before.strip().splitlines()
    after_lines = after.strip().splitlines()

    diff = difflib.unified_diff(
        before_lines, after_lines, fromfile=f"{path} (before)", tofile=f"{path} (after)", lineterm=""
    )
    return "\n".join(diff)