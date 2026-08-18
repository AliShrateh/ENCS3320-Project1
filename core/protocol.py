import json
import struct

HEADER_SIZE = 4  


def send_msg(sock, obj: dict):
    """
    Serializes `obj` to JSON, prefixes it with a 4-byte length header,
    and sends everything over `sock`.
    """
    payload = json.dumps(obj, ensure_ascii=False).encode("utf-8")
    header = struct.pack("!I", len(payload))  # "!I" = network byte order, unsigned int
    sock.sendall(header + payload)


def _recv_exact(sock, n: int) -> bytes:
    data = b""
    while len(data) < n:
        chunk = sock.recv(n - len(data))
        if not chunk:
            return b"" 
        data += chunk
    return data


def recv_msg(sock):
    header = _recv_exact(sock, HEADER_SIZE)
    if not header:
        return None

    (length,) = struct.unpack("!I", header)
    payload = _recv_exact(sock, length)
    if not payload:
        return None

    return json.loads(payload.decode("utf-8"))