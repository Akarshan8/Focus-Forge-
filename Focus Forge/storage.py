
# Data Storage for FocusForge

import json
import os

# Name of the storage file
DATA_FILE = "focusforge_data.json"


# Save data
def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)


# Load data
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)

    return {
        "tasks": [],
        "activities": [],
        "study_minutes": 0,
        "completed_sessions": 0
    }
