import os
import socket
import threading
from urllib.parse import urlparse, parse_qs

from config.config_loader import load_config, get_project_root
from web import pages

FORBIDDEN_PATHS = {"/config.json", "/server/logger.py", "/admin"}


def _build_response(status_code: int, status_text: str, body: str,
                     content_type: str = "text/html; charset=utf-8",
                     extra_headers: dict = None) -> bytes:
    body_bytes = body.encode("utf-8") if isinstance(body, str) else body
    headers = [
        f"HTTP/1.1 {status_code} {status_text}",
        f"Content-Type: {content_type}",
        f"Content-Length: {len(body_bytes)}",
        "Connection: close",
    ]
    if extra_headers:
        for k, v in extra_headers.items():
            headers.append(f"{k}: {v}")
    header_block = "\r\n".join(headers) + "\r\n\r\n"
    return header_block.encode("utf-8") + body_bytes


def _route(path: str, query_params: dict, config: dict) -> bytes:
    if path in FORBIDDEN_PATHS:
        body = pages.error_page(403, "Forbidden - You do not have permission to access this resource.")
        return _build_response(403, "Forbidden", body)

    if path in ("/", "/index.html", "/home"):
        body = pages.home_page(config)
        return _build_response(200, "OK", body)

    if path == "/dashboard":
        body = pages.dashboard_page()
        return _build_response(200, "OK", body)

    if path == "/history":
        body = pages.history_page()
        return _build_response(200, "OK", body)

    if path == "/statistics":
        body = pages.statistics_page()
        return _build_response(200, "OK", body)

    if path == "/search":
        flat_params = {k: v[0] for k, v in query_params.items()}
        body = pages.search_page(flat_params)
        return _build_response(200, "OK", body)

    if path == "/download":
        from server.logger import get_log_file_path
        log_path = get_log_file_path()
        if log_path and os.path.exists(log_path):
            with open(log_path, "rb") as f:
                data = f.read()
            return _build_response(
                200, "OK", data,
                content_type="application/octet-stream",
                extra_headers={"Content-Disposition": "attachment; filename=server_log.jsonl"},
            )
        body = pages.error_page(404, "Log file not found.")
        return _build_response(404, "Not Found", body)

    body = pages.error_page(404, "Page Not Found - The page you requested does not exist.")
    return _build_response(404, "Not Found", body)


def _handle_client(conn, addr, config):
    try:
        raw = conn.recv(4096)
        if not raw:
            conn.close()
            return

        try:
            request_text = raw.decode("utf-8", errors="replace")
            request_line = request_text.split("\r\n")[0]
            method, target, http_version = request_line.split(" ")
        except Exception:
            body = pages.error_page(400, "Bad Request - Malformed HTTP request.")
            conn.sendall(_build_response(400, "Bad Request", body))
            conn.close()
            return

        if method != "GET":
            body = pages.error_page(400, "Bad Request - Only GET is supported.")
            conn.sendall(_build_response(400, "Bad Request", body))
            conn.close()
            return

        parsed = urlparse(target)
        path = parsed.path
        query_params = parse_qs(parsed.query)

        response = _route(path, query_params, config)
        conn.sendall(response)

    except Exception as e:
        print(f"[HTTP] Error handling {addr}: {e}")
    finally:
        conn.close()


def start_http_server(host: str, port: int):
    config = load_config()

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((host, port))
    server_socket.listen(20)

    print(f"HTTP Server started on port {port}.")

    def accept_loop():
        while True:
            try:
                conn, addr = server_socket.accept()
            except OSError:
                break
            threading.Thread(target=_handle_client, args=(conn, addr, config), daemon=True).start()

    thread = threading.Thread(target=accept_loop, daemon=True)
    thread.start()
    return server_socket, thread