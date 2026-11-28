#!/usr/bin/env python3
"""
TOOL 22 — WI-FI SCANNER (information only)
Lists the Wi-Fi networks your machine can hear: names, signal strength,
channel, and — the security part — what kind of lock each one uses.
Listening is passive; this tool connects to nothing.

HOW TO USE: fill in CONFIG, then run:  python3 22_wifi_scanner.py
(Linux with NetworkManager's nmcli — standard on Kali/Ubuntu.)
"""
import subprocess

# ================= CONFIG — FILL IN YOUR INFO =================
SHOW_OPEN_ONLY = False      # True = only list networks with NO password
MIN_SIGNAL = 0              # ignore networks weaker than this (0–100)
# ===============================================================

GRADE = [("WPA3", "Strong — modern lock"),
         ("WPA2", "Good — the standard lock"),
         ("WPA", "Weak — first-generation lock, upgrade it"),
         ("WEP", "BROKEN — a lock from 1999, opens in minutes"),
         ("", "OPEN — no lock at all")]


def grade(security):
    for key, label in GRADE:
        if key and key in security:
            return label
    return "OPEN — no lock at all" if not security else security


def main():
    try:
        out = subprocess.run(
            ["nmcli", "-t", "-f", "SSID,SIGNAL,CHAN,SECURITY",
             "dev", "wifi", "list", "--rescan", "yes"],
            capture_output=True, text=True, timeout=30).stdout
    except FileNotFoundError:
        raise SystemExit("[!] nmcli not found — this tool needs NetworkManager.")
    rows = []
    for line in out.splitlines():
        parts = line.split(":")
        if len(parts) < 4 or not parts[0]:
            continue
        ssid, signal, chan, security = parts[0], int(parts[1]), parts[2], parts[3]
        if signal < MIN_SIGNAL:
            continue
        if SHOW_OPEN_ONLY and security:
            continue
        rows.append((signal, ssid, chan, security))
    rows.sort(reverse=True)
    print(f" {'NETWORK':<28} {'SIGNAL':<7} {'CH':<4} LOCK")
    print(" " + "-" * 66)
    for signal, ssid, chan, security in rows:
        print(f" {ssid:<28} {signal:<7} {chan:<4} {grade(security)}")
    print(f"\n{len(rows)} networks heard. YOUR job as a defender:")
    print("make sure YOUR router is WPA2 or WPA3 — never WEP, never open.")


if __name__ == "__main__":
    main()
