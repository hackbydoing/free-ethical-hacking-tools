#!/usr/bin/env python3
"""
TOOL 17 — BRUTE-FORCE DETECTOR  (a defense tool)
Reads YOUR server's login log (auth.log) and raises the alarm when one
address fails to log in over and over — the fingerprint of a guessing
attack in progress.

HOW TO USE: fill in CONFIG, then run:  python3 17_bruteforce_detector.py
"""
import re
from collections import Counter, defaultdict

# ================= CONFIG — FILL IN YOUR INFO =================
LOG_FILE = "auth.log"       # YOUR server's login log (sample in the chapter)
THRESHOLD = 5               # failures from one IP that trigger an alert
# ===============================================================

FAILED = re.compile(r"Failed password for (?:invalid user )?(?P<user>\S+) "
                    r"from (?P<ip>\d+\.\d+\.\d+\.\d+)")
ACCEPTED = re.compile(r"Accepted password for (?P<user>\S+) "
                      r"from (?P<ip>\d+\.\d+\.\d+\.\d+)")


def main():
    failures = Counter()
    targets = defaultdict(set)
    successes = []
    try:
        lines = open(LOG_FILE, encoding="utf-8", errors="ignore")
    except FileNotFoundError:
        raise SystemExit(f"[!] No log at {LOG_FILE}.")
    with lines:
        for line in lines:
            fail = FAILED.search(line)
            if fail:
                failures[fail["ip"]] += 1
                targets[fail["ip"]].add(fail["user"])
            win = ACCEPTED.search(line)
            if win:
                successes.append((win["user"], win["ip"]))
    print(f"Login failures by address (threshold: {THRESHOLD})\n")
    alerted = False
    for ip, count in failures.most_common():
        flag = "  <<< ALERT: possible brute-force" if count >= THRESHOLD else ""
        if flag:
            alerted = True
        print(f"  {ip:<16} {count:>3} failures, users tried: "
              f"{', '.join(sorted(targets[ip]))}{flag}")
    for user, ip in successes:
        if failures[ip] >= THRESHOLD:
            print(f"\n  !!! {user} LOGGED IN from {ip} after "
                  f"{failures[ip]} failures — investigate NOW.")
    if not alerted:
        print("\nNo address crossed the threshold. Quiet night.")


if __name__ == "__main__":
    main()
