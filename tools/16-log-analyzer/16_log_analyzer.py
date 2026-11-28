#!/usr/bin/env python3
"""
TOOL 16 — LOG FILE ANALYZER
Reads a web server access log and answers the questions a defender
asks first: who showed up most, what did they ask for, and who got
errors (or was poking at things they shouldn't)?

HOW TO USE: fill in CONFIG, then run:  python3 16_log_analyzer.py
"""
import re
from collections import Counter

# ================= CONFIG — FILL IN YOUR INFO =================
LOG_FILE = "access.log"     # YOUR server's log (sample made in the chapter)
TOP_N = 5
# ===============================================================

# One line of a standard Apache/Nginx log, taken apart piece by piece.
LINE = re.compile(r'(?P<ip>\S+) \S+ \S+ \[.*?\] "(?P<method>\S+) (?P<path>\S+)[^"]*" '
                  r'(?P<status>\d{3}) (?P<size>\S+)')
SUSPICIOUS = (".php", "wp-admin", "../", ".env", "phpmyadmin", "shell",
              "SELECT", "union", "/etc/passwd")


def main():
    ips, paths, statuses = Counter(), Counter(), Counter()
    suspects = []
    total = 0
    try:
        lines = open(LOG_FILE, encoding="utf-8", errors="ignore")
    except FileNotFoundError:
        raise SystemExit(f"[!] No log at {LOG_FILE} — point CONFIG at your log.")
    with lines:
        for line in lines:
            match = LINE.search(line)
            if not match:
                continue
            total += 1
            ips[match["ip"]] += 1
            paths[match["path"]] += 1
            statuses[match["status"]] += 1
            if any(s in match["path"] for s in SUSPICIOUS):
                suspects.append((match["ip"], match["path"]))
    print(f"Parsed {total} requests from {LOG_FILE}\n")
    print(f"Top {TOP_N} visitors:")
    for ip, count in ips.most_common(TOP_N):
        print(f"  {ip:<16} {count} requests")
    print(f"\nTop {TOP_N} paths:")
    for path, count in paths.most_common(TOP_N):
        print(f"  {count:<5} {path}")
    print("\nStatus codes:", dict(statuses.most_common()))
    print(f"\nSuspicious requests: {len(suspects)}")
    for ip, path in suspects[:10]:
        print(f"  [!] {ip} asked for {path}")


if __name__ == "__main__":
    main()
