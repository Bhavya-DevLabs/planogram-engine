import os
import json
from typing import List, Dict, Any


def save_scores_json(filepath: str, scores: List[Dict[str, Any]]) -> None:
    """
    Saves scoring output to JSON file.
    Ensures directory exists.
    """
    # Ensure filepath is a string
    if not isinstance(filepath, str):
        raise TypeError(f"filepath must be str, got {type(filepath)}")

    folder = os.path.dirname(filepath)

    if folder and not os.path.exists(folder):
        os.makedirs(folder, exist_ok=True)

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(scores, f, indent=2)


def load_scores_json(filepath: str) -> List[Dict[str, Any]]:
    """
    Loads scoring output from JSON file.
    """
    if not isinstance(filepath, str):
        raise TypeError(f"filepath must be str, got {type(filepath)}")

    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")

    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)
