import threading
import time
from collections import Counter

_lock = threading.Lock()

_start_time = None
_active_clients = 0
_total_commands = 0
_last_execution_time = None  # timestamp string
_command_counter = Counter()
_success_count = 0
_failure_count = 0
_total_exec_time = 0.0


def init_stats():
    global _start_time
    _start_time = time.time()
    print("Statistics initialized.")


def client_connected():
    global _active_clients
    with _lock:
        _active_clients += 1


def client_disconnected():
    global _active_clients
    with _lock:
        _active_clients = max(0, _active_clients - 1)


def record_command(command, exec_time, status, timestamp):
    global _total_commands, _last_execution_time, _success_count, _failure_count, _total_exec_time
    with _lock:
        _total_commands += 1
        _last_execution_time = timestamp
        _command_counter[command] += 1
        _total_exec_time += exec_time
        if status == "Success":
            _success_count += 1
        else:
            _failure_count += 1


def get_snapshot():
    """Returns a dict with all current statistics (used by the web server)."""
    with _lock:
        uptime_seconds = int(time.time() - _start_time) if _start_time else 0
        most_common = _command_counter.most_common(1)
        avg_time = (_total_exec_time / _total_commands) if _total_commands else 0.0
        return {
            "active_clients": _active_clients,
            "total_commands": _total_commands,
            "last_execution_time": _last_execution_time,
            "uptime_seconds": uptime_seconds,
            "most_frequent_command": most_common[0][0] if most_common else "N/A",
            "average_exec_time": round(avg_time, 4),
            "successful_requests": _success_count,
            "failed_requests": _failure_count,
        }


def format_uptime(seconds: int) -> str:
    h, rem = divmod(seconds, 3600)
    m, s = divmod(rem, 60)
    return f"{h:02d}:{m:02d}:{s:02d}"