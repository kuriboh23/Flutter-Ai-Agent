# text_cleaner.py

import re

ansi_escape = re.compile(r'(?:\x1B[@-_][0-?]*[ -/]*[@-~])')

def strip_ansi_and_escapes(text: str) -> str:
    """
    Removes ANSI coloring + visible python escape codes like \\n from LLM outputs.
    """
    # Remove ANSI escape codes
    no_ansi = ansi_escape.sub('', text)

    # Convert common escaped formatting to real formatting
    cleaned = (
        no_ansi.encode('utf-8')
        .decode("unicode_escape")
        .replace('\\t', '    ')
    )

    return cleaned.strip()