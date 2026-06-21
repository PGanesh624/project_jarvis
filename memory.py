import json

MEMORY_FILE = "memory.json"

def load_memory():
    try:
        with open(MEMORY_FILE, "r") as file:
            return json.load(file)
    except:
        return {}

def save_memory(data):
    with open(MEMORY_FILE, "w") as file:
        json.dump(data, file, indent=4)

def remember(key, value):
    data = load_memory()
    key = key.lower().strip()
    data[key] = value.strip()
    print("Saving:", key, value)  # DEBUG
    save_memory(data)

def recall(key):
    data = load_memory()
    key = key.lower().strip()
    return data.get(key, "I don't remember that.")