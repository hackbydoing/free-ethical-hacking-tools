#!/usr/bin/env python3
"""
TOOL 19 — WEBSITE CHANGE MONITOR
Visits YOUR website, fingerprints the page, and keeps the fingerprint.
Run it on a schedule and it notices defacements, injected junk, and
"the page is just… gone" before your visitors do.

HOW TO USE: fill in CONFIG, then run:  python3 19_website_monitor.py
"""
import hashlib
import json
import os
import urllib.request

# ================= CONFIG — FILL IN YOUR INFO =================
URL = "http://127.0.0.1:8000"    # YOUR website
STATE_FILE = "page_state.json"
# ===============================================================


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "SiteMonitor-Lab"})
    with urllib.request.urlopen(req, timeout=8) as resp:
        return resp.status, resp.read()


def main():
    try:
        status, body = fetch(URL)
    except Exception as err:
        print(f"[ALERT] {URL} did not answer: {err}")
        return
    digest = hashlib.sha256(body).hexdigest()
    state = {}
    if os.path.exists(STATE_FILE):
        state = json.load(open(STATE_FILE))
    old = state.get(URL)
    if old is None:
        print(f"First look at {URL}: HTTP {status}, "
              f"{len(body)} bytes. Fingerprint saved.")
    elif old != digest:
        print(f"[ALERT] {URL} CHANGED since last check!")
        print("  If you didn't edit it, look now — defacement and")
        print("  injected spam pages start exactly like this.")
    else:
        print(f"{URL}: unchanged (HTTP {status}, {len(body)} bytes).")
    state[URL] = digest
    with open(STATE_FILE, "w") as fh:
        json.dump(state, fh, indent=1)


if __name__ == "__main__":
    main()
