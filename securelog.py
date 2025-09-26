import os
import json
import hashlib
import datetime

LOG_FILE = "securelog.json"

def get_last_hash():
    if not os.path.exists(LOG_FILE):
        return "0"
    with open(LOG_FILE, "r") as f:
        logs = json.load(f)
        return logs[-1]["hash"] if logs else "0"

def add_log(message, level="INFO"):
    last_hash = get_last_hash()
    timestamp = datetime.datetime.utcnow().isoformat()
    data = f"{timestamp}|{level}|{message}|{last_hash}"
    entry_hash = hashlib.sha256(data.encode()).hexdigest()
    
    log_entry = {
        "timestamp": timestamp,
        "level": level,
        "message": message,
        "prev_hash": last_hash,
        "hash": entry_hash
    }
    
    logs = []
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            logs = json.load(f)
    logs.append(log_entry)
    
    with open(LOG_FILE, "w") as f:
        json.dump(logs, f, indent=2)
    
    print(f"✅ Log added: {message}")

if __name__ == "__main__":
    add_log("System started")
