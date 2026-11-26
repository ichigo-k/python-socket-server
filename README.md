# Python Socket Server

A minimal multi-threaded TCP server and client in pure Python, built to learn how messages are framed over a raw socket.

## How it works

TCP is a byte stream, so the receiver needs to know where one message ends and the next begins. Each message here is sent in two parts:

1. a fixed-size **64-byte header** holding the message length, space-padded,
2. the **message body**, UTF-8 encoded.

The server reads the header first, then reads exactly that many bytes. Sending `!DISCONNECT` closes the connection cleanly. Every client runs on its own thread, and the server logs how many connections are active.

```
[64-byte length header][message bytes]
```

## Layout

```
server.py                  accept loop, one thread per client
client.py                  interactive client
config.py                  host, port (4000), header size, encoding, disconnect message
utils/handle_client.py     read header → read body → print
utils/send_msg.py          encode, pad header, send
```

## Running it

```bash
python3 server.py     # terminal 1
python3 client.py     # terminal 2 (and 3, 4…)
```

Type messages in the client. They appear in the server log tagged with the client's address.

## Tech

Python 3 · `socket` · `threading`
