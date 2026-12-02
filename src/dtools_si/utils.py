import json
from pathlib import Path

def remove_none_values(d: dict) -> dict:
    """
    Remove keys with None values from a dictionary.
    """
    return {k: v for k, v in d.items() if v is not None}

def save_json(data: dict, file_path: str | Path) -> None:
    """
    Save a dictionary as a JSON file.
    """
    with open(file_path, "w") as f:
        json.dump(data, f, indent=4)


def parse_json_body(content: bytes) -> dict:
    """
    Parse a JSON response body. Returns an empty dict when the body is empty
    (e.g. MarkAsImported calls that return no content).
    """
    if not content or not content.strip():
        return {}
    return json.loads(content)
