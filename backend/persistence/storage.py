import os
import json
import datetime
from typing import Any, Dict, Optional

# --------------------------------------------
# JSON Persistence Layer for Planogram Engine
# --------------------------------------------
# Responsibilities:
# - Create timestamped run folders
# - Save intermediate artifacts (scores, allocator output, placements)
# - Provide helper for loading prior runs
# --------------------------------------------

BASE_DIR = os.path.join("backend", "persistence", "runs")


def ensure_base_dir():
    if not os.path.exists(BASE_DIR):
        os.makedirs(BASE_DIR)


def create_run_folder(prefix: str = "run") -> str:
    """
    Creates a unique run folder using:
        prefix_YYYYMMDD_HHMMSS
    Returns absolute folder path.
    """
    ensure_base_dir()
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    folder_name = f"{prefix}_{ts}"
    folder_path = os.path.join(BASE_DIR, folder_name)
    os.makedirs(folder_path, exist_ok=True)
    return folder_path


def save_json(data: Any, folder_path: str, filename: str) -> str:
    """
    Saves a Python object as JSON inside the provided run folder.
    Returns the absolute file path.
    """
    fpath = os.path.join(folder_path, f"{filename}.json")

    with open(fpath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

    return fpath


def load_json(folder_path: str, filename: str) -> Optional[Dict]:
    """
    Loads a JSON file from a given run folder.
    Returns None if the file does not exist.
    """
    fpath = os.path.join(folder_path, f"{filename}.json")

    if not os.path.exists(fpath):
        return None

    with open(fpath, "r", encoding="utf-8") as f:
        return json.load(f)
