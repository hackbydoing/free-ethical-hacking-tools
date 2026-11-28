#!/usr/bin/env python3
"""
TOOL 05 — PACKET SNIFFER (your own traffic)
Watches packets fly past YOUR machine and prints a plain-English summary:
who talked to whom, on which port, using which protocol.

LAB RULE: Sniff ONLY your own machine's traffic, on your own network.
Needs admin rights (raw sockets): run with sudo on Linux.

HOW TO USE: fill in CONFIG, then run:  sudo python3 05_packet_sniffer.py
"""
import socket
import struct
from datetime import datetime

# ================= CONFIG — FILL IN YOUR INFO =================
PACKET_COUNT = 20           # stop after this many packets
INTERFACE_IP = ""           # "" = sniff everything this machine hears
# ===============================================================

PROTO_NAMES = {1: "ICMP (ping)", 6: "TCP", 17: "UDP"}


def parse_ip_header(raw):
    """Peel the IP wrapper off a packet and read the label."""
    version_ihl = raw[0]
    ihl = (version_ihl & 0x0F) * 4
    proto = raw[9]
    src = socket.inet_ntoa(raw[12:16])
    dst = socket.inet_ntoa(raw[16:20])
    return src, dst, proto, ihl


def parse_ports(raw, proto, ihl):
    """For TCP/UDP, the first 4 bytes after the IP header are the ports."""
    if proto in (6, 17):
        src_port, dst_port = struct.unpack("!HH", raw[ihl:ihl + 4])
        return src_port, dst_port
    return None, None


def main():
    try:
        sniffer = socket.socket(socket.AF_PACKET, socket.SOCK_RAW,
                                socket.ntohs(0x0003))
    except PermissionError:
        raise SystemExit("[!] Raw sockets need admin rights — run with sudo.")
    except AttributeError:
        raise SystemExit("[!] This simple version is Linux-only (AF_PACKET).")

    print(f"Listening… will summarise {PACKET_COUNT} packets. Ctrl+C to stop.")
    print(f" {'TIME':<10} {'FROM':<22} {'TO':<22} PROTOCOL")
    seen = 0
    while seen < PACKET_COUNT:
        raw, _ = sniffer.recvfrom(65535)
        if len(raw) < 34 or raw[12:14] != b"\x08\x00":   # IPv4 only
            continue
        frame = raw[14:]                                   # strip Ethernet
        src, dst, proto, ihl = parse_ip_header(frame)
        sport, dport = parse_ports(frame, proto, ihl)
        name = PROTO_NAMES.get(proto, f"proto {proto}")
        left = f"{src}:{sport}" if sport else src
        right = f"{dst}:{dport}" if dport else dst
        print(f" {datetime.now():%H:%M:%S}   {left:<22} {right:<22} {name}")
        seen += 1
    print("\nDone — that was YOUR traffic, on YOUR machine.")


if __name__ == "__main__":
    main()
