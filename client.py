import socket
from config import ADDR, CLIENT, DISCONNECT_MSG
from utils.send_msg import send_msg

CLIENT.connect(ADDR)
while True:
    try:
        message = input("Enter message: ")
        send_msg(message)
    except:
        print("You are disconnected! -- from the server")
        exit()