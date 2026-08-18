from config.config_loader import load_config
from client.tcp_client import run_client


def main():
    config = load_config()
    host = input("Server IP [default: localhost]: ").strip() or "localhost"
    port = config["tcp_port"]
    run_client(host, port)


if __name__ == "__main__":
    main()