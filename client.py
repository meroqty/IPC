import socket
import sys

expression = sys.argv[1] if len(sys.argv) > 1 else "12+30*2"

with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as client:
    client.connect("/tmp/calc.sock")
    client.sendall(expression.encode())
    client.shutdown(socket.SHUT_WR)
    data = b""
    while True:
        chunk = client.recv(4096)
        if not chunk:
            break
        data += chunk
    print(data.decode())
