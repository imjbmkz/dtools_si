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