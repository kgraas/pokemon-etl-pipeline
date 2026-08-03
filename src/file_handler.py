import json
from pathlib import Path
from logger import get_logger

logger = get_logger()

def save_json(data, filepath):
    """
    Save a Python object as a JSON file.
    """

    Path(filepath).parent.mkdir(parents=True, exist_ok=True)

    with open(filepath, "w") as file:
        json.dump(data, file, indent=4)

    logger.info(f"Saving JSON file: {filepath}")


def load_json(filepath):
    """
    Load a JSON file into a Python object.
    """

    with open(filepath, "r") as file:
        return json.load(file)