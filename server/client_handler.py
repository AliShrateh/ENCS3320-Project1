import threading
import time
from datetime import datetime

from core.protocol import send_msg, recv_msg
from core.validator import validate_request
from core.commands import execute_command
from server import logger, stats


def handle_client(conn, addr, thread_name):
    client_ip, client_port = addr
    print(f"Client connected:\n{client_ip}:{client_port}\n{thread_name} created.")

    stats.client_connected()

    try:
        while True:
            request = recv_msg(conn)
            if request is None:
                break

            command = str(request.get("command", "")).upper().strip()

            if command == "EXIT":
                break

            is_valid, error = validate_request(request)
            params = request.get("params", "")

            if not is_valid:
                response = {
                    "status": "Failure",
                    "output": error,
                    "exec_time": 0.0,
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                }
                send_msg(conn, response)
                logger.log_request(client_ip, client_port, command, params, 0.0, "Failure")
                stats.record_command(command, 0.0, "Failure", response["timestamp"])
                continue
            start = time.perf_counter()
            success, output = execute_command(command, params)
            exec_time = time.perf_counter() - start
            status = "Success" if success else "Failure"
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            response = {
                "status": status,
                "output": output,
                "exec_time": round(exec_time, 4),
                "timestamp": timestamp,
            }
            send_msg(conn, response)
            logger.log_request(client_ip, client_port, command, params, exec_time, status)
            stats.record_command(command, exec_time, status, timestamp)

    except (ConnectionResetError, BrokenPipeError):
        print(f"Client {client_ip}:{client_port} disconnected abruptly.")
    except Exception as e:
        print(f"Error handling client {client_ip}:{client_port}: {e}")
    finally:
        conn.close()
        stats.client_disconnected()
        print(f"Connection with {client_ip}:{client_port} closed. {thread_name} terminated.")


def start_client_thread(conn, addr, thread_count):
    thread_name = f"Thread-{thread_count}"
    t = threading.Thread(target=handle_client, args=(conn, addr, thread_name), daemon=True)
    t.start()
    return t