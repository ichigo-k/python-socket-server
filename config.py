import socket

PORT = 4000
SERVER =  socket.gethostbyname(socket.gethostname())
ADDR = (SERVER, PORT)
HEADER = 64
FORMAT= 'utf-8'
DISCONNECT_MSG = "!DISCONNECT"
CLIENT = socket.socket(socket.AF_INET, socket.SOCK_STREAM)