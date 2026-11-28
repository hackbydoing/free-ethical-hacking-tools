#!/usr/bin/env python3
"""
TOOL 24 — SYSTEM INFO & PROCESS MONITOR
A health report for YOUR machine: system facts, the hungriest processes,
and listening network ports — the three places trouble shows up first.
Pure stdlib (reads /proc on Linux).

HOW TO USE: just run it:  python3 24_system_monitor.py
"""
import os
import platform
import socket
import subprocess
from datetime import datetime

# ================= CONFIG — FILL IN YOUR INFO =================
TOP_PROCESSES = 8
CPU_ALERT = 80.0            # flag processes above this % CPU
# ===============================================================


def system_facts():
    print("=" * 58)
    print(f" SYSTEM REPORT — {datetime.now():%Y-%m-%d %H:%M:%S}")
    print("=" * 58)
    print(f" Hostname : {socket.gethostname()}")
    print(f" System   : {platform.system()} {platform.release()} ({platform.machine()})")
    print(f" Python   : {platform.python_version()}")
    try:
        load1 = os.getloadavg()[0]
        print(f" Load avg : {load1:.2f} over the last minute")
    except OSError:
        pass


def top_processes():
    print(f"\n Top {TOP_PROCESSES} processes by CPU:")
    out = subprocess.run(["ps", "-eo", "pid,comm,%cpu,%mem", "--sort=-%cpu"],
                         capture_output=True, text=True).stdout.splitlines()
    print("  " + out[0])
    for line in out[1:TOP_PROCESSES + 1]:
        print("  " + line)
        try:
            if float(line.split()[-2]) >= CPU_ALERT:
                print("    ^-- hot process: if you don't know it, investigate.")
        except (ValueError, IndexError):
            pass


def listening_ports():
    print("\n Listening ports (doors YOUR machine has open):")
    out = subprocess.run(["ss", "-tlnp"], capture_output=True, text=True).stdout
    if out.strip():
        for line in out.splitlines()[1:]:
            print("  " + line)
    else:
        print("  (ss not available — try: netstat -tlnp)")


if __name__ == "__main__":
    system_facts()
    top_processes()
    listening_ports()
    print("\nBaseline this on a healthy day — future-you compares against it.")
