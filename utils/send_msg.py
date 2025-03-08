from config import FORMAT, HEADER, CLIENT


def send_msg(msg):
    message = msg.encode(FORMAT)
    msg_len = len(message)
    send_len = str(msg_len).encode(FORMAT)
    send_len += b' '* (HEADER - len(send_len))
    CLIENT.send(send_len)
    CLIENT.send(message)