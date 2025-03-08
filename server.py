import socket
import threading

from utils.handle_client import handle_client
from config import PORT, ADDR, SERVER

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(ADDR)


def start():
    server.listen()
    print(f"[RUNNING] Server is running on port: http://{SERVER}:{PORT} ... ")
    while True:
        conn, addr  = server.accept()
        thread = threading.Thread(target=handle_client, args = (conn, addr))
        thread.start()
        print(f"[ACTIVE CONNECTIONS] {threading.active_count() -1}")

print("[STARTING] Server is starting ...")
start()