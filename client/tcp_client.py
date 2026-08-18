import socket

from core.protocol import send_msg, recv_msg
from core.commands import MENU_MAP, REQUIRES_PARAM

MENU_TEXT = """
"
 Network Diagnostic System
"
1. Ping Host
2. Trace Route
3. DNS Lookup
4. IP Configuration
5. Routing Table
6. ARP Table
7. Active TCP Connections
8. Exit
"""


def print_response(command, params, response: dict):
    label = f"{command} {params}".strip()
    print("\n=========================================")
    print(f"Command : {label}")
    print(f"Status  : {response.get('status')}")
    print(f"Time    : {response.get('exec_time')} seconds")
    print("-----------------------------------------")
    print(response.get("output", ""))
    print("=========================================")


def run_client(host: str, port: int):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((host, port))
    print(f"Connected to server {host}:{port}")

    try:
        while True:
            print(MENU_TEXT)
            choice = input("Select: ").strip()

            if choice == "8":
                send_msg(sock, {"command": "EXIT", "params": ""})
                print("Closing connection...")
                break

            command = MENU_MAP.get(choice)
            if not command:
                print("Invalid selection. Please choose 1-8.")
                continue

            params = ""
            if command in REQUIRES_PARAM:
                params = input("Enter hostname: ").strip()

            send_msg(sock, {"command": command, "params": params})

            response = recv_msg(sock)
            if response is None:
                print("Server closed the connection.")
                break

            print_response(command, params, response)
            input("Press ENTER to continue...")

    except KeyboardInterrupt:
        print("\nInterrupted by user.")
    finally:
        sock.close()
        print("Connection closed.")