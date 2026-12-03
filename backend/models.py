"""
Model: saves form entries in data/entries.json and reads them back.
Supplied - no changes needed. Routes in app.py call these two functions.
"""
import json
import os
from datetime import datetime

DATA_FILE = os.environ.get(
    "TEAM_DATA_FILE",
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "entries.json"),
)


def get_entries():
    """Return a list of all saved entries (each entry is a dictionary)."""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, encoding="utf-8") as f:
        return json.load(f)


def save_entry(entry):
    """Add the time to one entry and save it at the end of the file."""
    entry["submitted"] = datetime.now().strftime("%Y-%m-%d %H:%M")
    entries = get_entries()
    entries.append(entry)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(entries, f, indent=2)
