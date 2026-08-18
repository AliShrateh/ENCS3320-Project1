import platform
import subprocess

_SYSTEM = platform.system().lower()
IS_WINDOWS = _SYSTEM == "windows"
IS_MAC = _SYSTEM == "darwin"

MENU_MAP = {
    "1": "PING",
    "2": "TRACERT",
    "3": "NSLOOKUP",
    "4": "IPCONFIG",
    "5": "ROUTE",
    "6": "ARP",
    "7": "NETSTAT",
}

REQUIRES_PARAM = {"PING", "TRACERT", "NSLOOKUP"}


def _run(cmd_list, timeout=15):
    try:
        result = subprocess.run(
            cmd_list,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        output = (result.stdout or "") + (result.stderr or "")
        success = (result.returncode == 0)
        return success, output.strip()

    except subprocess.TimeoutExpired:
        return False, "Command timed out."

    except FileNotFoundError:
        return False, "Command not available on this system."

    except Exception as e:
        return False, f"Execution error: {e}"


def execute_command(command: str, params: str = ""):
    command = command.upper().strip()

    if command == "PING":
        if not params:
            return False, "Missing hostname for PING."

        cmd = (
            ["ping", "-n", "4", params]
            if IS_WINDOWS
            else ["ping", "-c", "4", params]
        )

        return _run(cmd)

    elif command == "TRACERT":
        if not params:
            return False, "Missing hostname for TRACERT."

        if IS_WINDOWS:
            # Limit hops and wait time per hop so the command
            # finishes within the server timeout.
            cmd = ["tracert", "-h", "10", "-w", "1000", params]
        else:
            cmd = ["traceroute", "-m", "10", "-w", "1", params]

        return _run(cmd, timeout=20)

    elif command == "NSLOOKUP":
        if not params:
            return False, "Missing hostname for NSLOOKUP."

        return _run(["nslookup", params])

    elif command == "IPCONFIG":
        if IS_WINDOWS:
            cmd = ["ipconfig", "/all"]
        elif IS_MAC:
            cmd = ["ifconfig"]
        else:
            cmd = ["ip", "addr"]

        return _run(cmd)

    elif command == "ROUTE":
        if IS_WINDOWS:
            cmd = ["route", "print"]
        elif IS_MAC:
            cmd = ["netstat", "-rn"]
        else:
            cmd = ["ip", "route"]

        return _run(cmd)

    elif command == "ARP":
        cmd = ["arp", "-a"]
        return _run(cmd)

    elif command == "NETSTAT":
        cmd = (
            ["netstat", "-an"]
            if IS_WINDOWS
            else ["netstat", "-ant"]
        )

        return _run(cmd)

    else:
        return False, f"Unknown command: {command}"