from core.commands import MENU_MAP, REQUIRES_PARAM

VALID_COMMANDS = set(MENU_MAP.values())  # {"PING", "TRACERT", "NSLOOKUP", ...}


def validate_request(request: dict):
    """
    request example: {"command": "PING", "params": "google.com"}

    Returns (is_valid: bool, error_message: str or None)
    """
    if not isinstance(request, dict):
        return False, "Malformed request."

    command = request.get("command", "")
    params = request.get("params", "")

    if not command:
        return False, "Missing 'command' field."

    command = command.upper().strip()

    if command == "EXIT":
        return True, None

    if command not in VALID_COMMANDS:
        return False, f"Unsupported command: {command}"

    if command in REQUIRES_PARAM and not str(params).strip():
        return False, f"{command} requires a hostname parameter."

    return True, None