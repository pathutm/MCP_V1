# Execution logs
import json
from datetime import datetime
from pathlib import Path

LOG_FILE = Path("logs/executions.json")
LOG_FILE.parent.mkdir(exist_ok=True)

def log_execution(tool: str, input: dict, status: str):
    entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "tool": tool,
        "input": input,
        "status": status,
    }

    with LOG_FILE.open("a") as f:
        f.write(json.dumps(entry) + "\n")
