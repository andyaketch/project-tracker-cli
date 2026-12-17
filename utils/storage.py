import json
import logging
import os
from models.user import User

DATA_FILE = os.path.join("data", "data.json")


def save_data(users, path=None):
    path = path or DATA_FILE
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    try:
        with open(path, "w") as f:
            json.dump([u.to_dict() for u in users], f, indent=2)
    except OSError as e:
        logging.error("Could not save file: %s", e)
        print("Could not save data")


def load_data(path=None):
    path = path or DATA_FILE
    try:
        with open(path, "r") as f:
            raw = json.load(f)
        return [User.from_dict(item) for item in raw]
    except FileNotFoundError:
        return []
    except (json.JSONDecodeError, KeyError, TypeError):
        logging.error("Data file is malformed: %s", path)
        print("Data file is broken, starting with empty data")
        return []