#!/usr/bin/env python3
"""
TOOL 12 — HASH CRACKER (lab edition)
Tries every word in a wordlist against LAB hashes you made yourself,
to prove — on your own data — why weak passwords fall in seconds.

LAB RULE: ONLY crack hashes YOU generated for practice. The chapter
shows you how to make them. Cracking anyone else's is a crime, full stop.

HOW TO USE: fill in CONFIG, then run:  python3 12_hash_cracker.py
"""
import hashlib
import time

# ================= CONFIG — FILL IN YOUR INFO =================
TARGET_HASH = "5f4dcc3b5aa765d61d8327deb882cf99"  # lab hash YOU made
ALGORITHM = "md5"           # md5 / sha1 / sha256 — must match how it was made
WORDLIST = "wordlist.txt"   # one guess per line (Tool 15 makes these)
# ===============================================================


def main():
    print(f"Cracking {ALGORITHM} hash {TARGET_HASH[:16]}…")
    print(f"Wordlist: {WORDLIST}\n")
    started = time.time()
    tries = 0
    try:
        words = open(WORDLIST, encoding="utf-8", errors="ignore")
    except FileNotFoundError:
        raise SystemExit(f"[!] No wordlist at {WORDLIST} — build one with Tool 15.")
    with words:
        for line in words:
            guess = line.strip()
            if not guess:
                continue
            tries += 1
            digest = hashlib.new(ALGORITHM, guess.encode()).hexdigest()
            if digest == TARGET_HASH.lower():
                took = time.time() - started
                print(f" CRACKED in {tries} tries ({took:.2f}s):  {guess}")
                print(" Lesson: if your password is in a wordlist,")
                print(" it is not a password. It is a countdown.")
                return
    print(f" Not found after {tries} tries. The wordlist is the limit —")
    print(" a strong, unique passphrase would never have shown up.")


if __name__ == "__main__":
    main()
