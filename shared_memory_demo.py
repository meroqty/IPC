from multiprocessing import Process, Semaphore
from multiprocessing.shared_memory import SharedMemory

def reader(name, ready):
    memory = SharedMemory(name=name)
    try:
        ready.acquire()
        message = bytes(memory.buf).split(b"\0", 1)[0].decode()
        print("Получено:", message)
    finally:
        memory.close()

if __name__ == "__main__":
    memory = SharedMemory(create=True, size=256)
    ready = Semaphore(0)
    process = Process(target=reader, args=(memory.name, ready))
    process.start()
    try:
        message = "Привет из общей памяти!".encode()
        memory.buf[:len(message) + 1] = message + b"\0"
        print("Отправлено:", message.decode(), flush=True)
        ready.release()
        process.join()
    finally:
        memory.close()
        memory.unlink()
