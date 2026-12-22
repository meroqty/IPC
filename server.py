import os
import socket
from calc import reply

path = "/tmp/calc.sock"

with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as server:
    server.bind(path)
    try:
        os.chmod(path, 0o600)
        server.listen(8)
        print("Сервер запущен:", path, flush=True)
        while True:
            conn, _ = server.accept()
            with conn:
                data = b""
                while len(data) <= 4096:
                    chunk = conn.recv(4096)
                    if not chunk:
                        break
                    data += chunk
                if len(data) > 4096:
                    answer = "error: слишком длинный запрос"
                else:
                    try:
                        answer = reply(data.decode())
                    except UnicodeError:
                        answer = "error: неверная кодировка"
                conn.sendall(answer.encode())
    except KeyboardInterrupt:
        pass
    finally:
        os.unlink(path)
