import json
import os

FILE = "data.json"

def load_data():
    if not os.path.exists(FILE):
        return []
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return []

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

def validate_value(val):
    try:
        val = float(val)
        if val < 0:
            raise ValueError
        return val
    except:
        print("Invalid input! Enter positive number.")
        return None