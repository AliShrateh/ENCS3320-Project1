import socket
import threading

from server.client_handler import start_client_thread


def start_tcp_server(host: str, port: int, max_clients: int = 20):
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((host, port))
    server_socket.listen(max_clients)

    print(f"TCP Server started on port {port}.")

    thread_count = 0

    def accept_loop():
        nonlocal thread_count
        print("Waiting for client connections...")
        while True:
            try:
                conn, addr = server_socket.accept()
            except OSError:
                break  # socket was closed (server shutting down)

            thread_count += 1
            start_client_thread(conn, addr, thread_count)
    accept_thread = threading.Thread(target=accept_loop, daemon=True)
    accept_thread.start()

    return server_socket, accept_thread