#!/usr/bin/env python3
"""
TOOL 02 — BANNER GRABBER
Connects to a service and reads its "name tag" — the greeting message that
usually announces the software and version (e.g. "SSH-2.0-OpenSSH_8.9").

LAB RULE: Only grab banners from machines you OWN or may test.

HOW TO USE: fill in CONFIG, then run:  python3 02_banner_grabber.py
"""
import socket

# ================= CONFIG — FILL IN YOUR INFO =================
TARGET = "127.0.0.1"        # a machine YOU OWN
PORTS = "22,80,443"         # ports to ask for a name tag
TIMEOUT = 3.0               # seconds to wait for the greeting
SEND_PROBE = True           # for shy services (HTTP), send a tiny request first
# ===============================================================


def grab_banner(target, port, timeout):
    """Connect, listen for the greeting, return it as clean text."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        sock.connect((target, port))
        try:
            data = sock.recv(1024)              # many services greet first
        except socket.timeout:
            data = b""
        if not data and SEND_PROBE:             # no greeting? ask politely
            sock.sendall(b"HEAD / HTTP/1.0\r\n\r\n")
            data = sock.recv(1024)
        return data.decode(errors="ignore").strip()
    except (ConnectionRefusedError, socket.timeout, OSError):
        return None
    finally:
        sock.close()


def main():
    print("=" * 58)
    print(f" BANNER GRABBER — target: {TARGET}")
    print("=" * 58)
    for part in PORTS.split(","):
        port = int(part.strip())
        banner = grab_banner(TARGET, port, TIMEOUT)
        if banner is None:
            print(f" Port {port:<6}: no answer (closed or filtered)")
        elif banner:
            first_line = banner.splitlines()[0]
            print(f" Port {port:<6}: {first_line}")
        else:
            print(f" Port {port:<6}: answered, but said nothing")


if __name__ == "__main__":
    main()
