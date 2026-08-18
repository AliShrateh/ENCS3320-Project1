import os
import time

print("Loading configuration...")
from config.config_loader import load_config, get_project_root
config = load_config()

from server import logger, stats
from server.tcp_server import start_tcp_server
from web.http_server import start_http_server


def main():
    project_root = get_project_root()
    log_path = os.path.join(project_root, config["log_file"])

    logger.init_logger(log_path)
    stats.init_stats()

    tcp_socket, _ = start_tcp_server(
        config["tcp_host"], config["tcp_port"], config["max_clients"]
    )
    http_socket, _ = start_http_server(
        config["http_host"], config["http_port"]
    )

    print(f"\nWeb dashboard available at: http://localhost:{config['http_port']}\n")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nShutting down server...")
        tcp_socket.close()
        http_socket.close()


if __name__ == "__main__":
    main()