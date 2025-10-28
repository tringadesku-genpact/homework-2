import os
import json
import logging

DATA_PATH = os.path.join("data", "gradebook.json")
"""Default path to the JSON file storing gradebook data."""

LOG_PATH = os.path.join("data", "gradebook.log")
"""Path to the log file for recording INFO and ERROR messages."""

# logging setup
os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)
logging.basicConfig(filename=LOG_PATH, level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

def _empty_store():
    """Return a new empty dictionary for students, courses, and enrollments."""
    return {"students": [], "courses": [], "enrollments": []}

def load_data(path=DATA_PATH):
    """Load gradebook data from a JSON file.

    Returns an empty structure if the file is missing or corrupted.
    Logs INFO when data is loaded successfully, or ERROR if issues occur.
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, dict):
            logging.error("Invalid root type in %s; resetting", path)
            return _empty_store()
        for key in ("students", "courses", "enrollments"):
            if key not in data or not isinstance(data[key], list):
                data[key] = []
        logging.info("Loaded data from %s", path)
        return data
    
    except FileNotFoundError:
        logging.info("Data file not found at %s; starting empty", path)
        print("Data file not found. Starting with an empty store.")
        return _empty_store()
    
    except json.JSONDecodeError as e:
        logging.error("Corrupted JSON at %s: %s", path, e)
        print("Data file appears corrupted. Starting fresh.")
        return _empty_store()
    

def save_data(data, path=DATA_PATH):
    """Save gradebook data to a JSON file.

    Creates the data folder if it does not exist.
    Logs INFO when saved successfully, or ERROR if permissions fail.
    """
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        logging.info("Saved data to %s", path)
    except PermissionError as e:
        logging.error("Permission denied writing %s: %s", path, e)
        print("Error: permission denied when writing the data file.")
