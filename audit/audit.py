import json
from datetime import datetime

def log_error(module, error):
    entry = {
        "module": module,
        "error": str(error),
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    try:
        with open("audit_log.json", "r") as f:
            data = json.load(f)
    except:
        data = []

    data.append(entry)

    with open("audit_log.json", "w") as f:
        json.dump(data, f, indent=2)
