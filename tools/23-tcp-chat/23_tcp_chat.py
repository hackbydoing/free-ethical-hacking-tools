#!/usr/bin/env python3
"""
TOOL 23 — TCP CLIENT/SERVER CHAT
The "hello world" of network programming: two small programs that talk
to each other over a socket. Everything else in this course — scanners,
grabbers, sniffers — is a variation on this one idea.

HOW TO USE:
  Terminal 1:  python3 23_tcp_chat.py server
  Terminal 2:  python3 23_tcp_chat.py client
  (On your own machine or between your own lab VMs.)
"""
import socket
import sys
import threading

# ================= CONFIG — FILL IN YOUR INFO =================
HOST = "127.0.0.1"          # server address (client connects here)
PORT = 50007                # any free port 1024–65535
# ===============================================================


def receive(sock):
    while True:
        try:
            data = sock.recv(1024)
        except OSError:
            return
        if not data:
            print("\n[the other side hung up]")
            return
        print(f"\nTHEM: {data.decode(errors='ignore')}\nYOU: ", end="", flush=True)


def chat(sock):
    threading.Thread(target=receive, args=(sock,), daemon=True).start()
    while True:
        try:
            message = input("YOU: ")
        except (EOFError, KeyboardInterrupt):
            break
        if message.lower() in ("quit", "exit"):
            break
        sock.sendall(message.encode())
    sock.close()


def server():
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind((HOST, PORT))
    srv.listen(1)
    print(f"Server listening on {HOST}:{PORT} — waiting for a client…")
    conn, addr = srv.accept()
    print(f"Client connected from {addr}. Type 'quit' to end.")
    chat(conn)
    srv.close()


def client():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((HOST, PORT))
    print(f"Connected to {HOST}:{PORT}. Type 'quit' to end.")
    chat(sock)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "server":
        server()
    elif len(sys.argv) > 1 and sys.argv[1] == "client":
        client()
    else:
        print(__doc__)
