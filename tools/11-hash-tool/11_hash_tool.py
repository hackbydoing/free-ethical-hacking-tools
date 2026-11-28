#!/usr/bin/env python3
"""
TOOL 11 — HASH GENERATOR & IDENTIFIER
Two jobs: (1) make a fingerprint (hash) of any text or file, and
(2) look at a mystery hash and make an educated guess what made it.

LAB RULE: Hash your OWN files and passwords you are testing in the lab.

HOW TO USE: fill in CONFIG, then run:  python3 11_hash_tool.py
"""
import hashlib

# ================= CONFIG — FILL IN YOUR INFO =================
TEXT = "password123"        # text to fingerprint ("" to skip)
FILE_PATH = ""              # or a file YOU OWN, e.g. "notes.txt"
MYSTERY_HASH = "5f4dcc3b5aa765d61d8327deb882cf99"  # a hash to identify
# ===============================================================

# Length + character set = the usual suspects. A guess, never a promise.
SIGNATURES = [
    (32, "MD5 (or MD4/NTLM) — old and broken, still everywhere"),
    (40, "SHA-1 — retired, but legacy systems keep it alive"),
    (56, "SHA-224"),
    (64, "SHA-256 — the modern workhorse"),
    (96, "SHA-384"),
    (128, "SHA-512 — the heavyweight"),
]


def identify(hash_text):
    h = hash_text.strip()
    if not all(c in "0123456789abcdefABCDEF" for c in h):
        return "Not plain hex — could be bcrypt ($2b$…), base64, or salted."
    for length, name in SIGNATURES:
        if len(h) == length:
            return name
    return f"Hex, {len(h)} characters — not a common length."


def main():
    if TEXT:
        print(f"Text: {TEXT!r}")
        for algo in ("md5", "sha1", "sha256", "sha512"):
            digest = hashlib.new(algo, TEXT.encode()).hexdigest()
            print(f"  {algo:<7} {digest}")
    if FILE_PATH:
        digest = hashlib.sha256()
        with open(FILE_PATH, "rb") as fh:
            for chunk in iter(lambda: fh.read(8192), b""):
                digest.update(chunk)
        print(f"\nFile: {FILE_PATH}\n  sha256  {digest.hexdigest()}")
        print("  Run this again tomorrow — if the fingerprint changed,")
        print("  the file changed. That idea becomes Tool 18.")
    if MYSTERY_HASH:
        print(f"\nMystery hash: {MYSTERY_HASH}")
        print(f"  Best guess : {identify(MYSTERY_HASH)}")


if __name__ == "__main__":
    main()
