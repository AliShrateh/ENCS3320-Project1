import json
import os
import threading
from datetime import datetime

_lock = threading.Lock()
_log_path = None


def init_logger(log_file_path: str):
    """Must be called once at server startup with the resolved log file path."""
    global _log_path
    _log_path = log_file_path
    os.makedirs(os.path.dirname(_log_path), exist_ok=True)
    if not os.path.exists(_log_path):
        open(_log_path, "w", encoding="utf-8").close()
    print("Logger initialized.")


def log_request(client_ip, client_port, command, params, exec_time, status):
    """
    Appends one log entry to the log file.
    status must be "Success" or "Failure".
    """
    entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "client_ip": client_ip,
        "client_port": client_port,
        "command": command,
        "params": params,
        "exec_time": round(exec_time, 4),
        "status": status,
    }
    with _lock:
        with open(_log_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    return entry


def read_all_logs():
    """Returns a list of all log entries (dicts), oldest first."""
    if not _log_path or not os.path.exists(_log_path):
        return []
    entries = []
    with _lock:
        with open(_log_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    try:
                        entries.append(json.loads(line))
                    except json.JSONDecodeError:
                        continue
    return entries


def get_log_file_path():
    return _log_path