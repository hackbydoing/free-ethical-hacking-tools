#!/usr/bin/env python3
"""
TOOL 18 — FILE INTEGRITY MONITOR
Takes a fingerprint (SHA-256) of every file in a folder you care about.
Run it again later and it tells you exactly what changed, appeared, or
vanished. This is how professionals spot tampered websites.

HOW TO USE: fill in CONFIG, then run:  python3 18_file_integrity.py
First run builds the baseline. Later runs compare against it.
"""
import hashlib
import json
import os

# ================= CONFIG — FILL IN YOUR INFO =================
WATCH_FOLDER = "website"    # folder YOU OWN (a copy of your site is fine)
BASELINE = "baseline.json"
# ===============================================================


def fingerprint(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(8192), b""):
            digest.update(chunk)
    return digest.hexdigest()


def snapshot(folder):
    result = {}
    for root, _dirs, files in os.walk(folder):
        for name in files:
            path = os.path.join(root, name)
            result[os.path.relpath(path, folder)] = fingerprint(path)
    return result


def main():
    now = snapshot(WATCH_FOLDER)
    if not os.path.exists(BASELINE):
        with open(BASELINE, "w") as fh:
            json.dump(now, fh, indent=1)
        print(f"Baseline saved: {len(now)} files fingerprinted in {BASELINE}.")
        print("Run me again any time — I'll report every change.")
        return
    before = json.load(open(BASELINE))
    changed = [f for f in now if f in before and now[f] != before[f]]
    added = [f for f in now if f not in before]
    removed = [f for f in before if f not in now]
    if not (changed or added or removed):
        print(f"All {len(now)} files match the baseline. Nothing moved.")
    for f in changed:
        print(f"  [CHANGED] {f}")
    for f in added:
        print(f"  [NEW]     {f}")
    for f in removed:
        print(f"  [MISSING] {f}")
    if changed or added or removed:
        print("\nIf YOU didn't make these changes, treat it as an incident.")


if __name__ == "__main__":
    main()
