#!/usr/bin/env python3
"""
TOOL 14 — PASSWORD STRENGTH AUDITOR
Grades a password the way an attacker sees it: length, variety, and —
the killer — whether it appears in lists of known/common passwords.

HOW TO USE: fill in CONFIG, then run:  python3 14_password_auditor.py
(For practice passwords only — never type a real one into any script,
including this one. Make up test passwords that are SIMILAR in style.)
"""
import math
import re

# ================= CONFIG — FILL IN YOUR INFO =================
TEST_PASSWORDS = ["password123", "Tr0ub4dor&3", "sunset-waffle-rocket-42",
                  "qwerty2024", "Xk9#mQ2$vL8p"]
COMMON = ["password", "123456", "qwerty", "letmein", "admin", "welcome",
          "iloveyou", "football", "monkey", "dragon", "master", "sunshine"]
# ===============================================================


def grade(pw):
    score = 0
    notes = []
    if len(pw) >= 16:
        score += 3; notes.append("Length 16+ — excellent")
    elif len(pw) >= 12:
        score += 2; notes.append("Length 12+ — good")
    elif len(pw) >= 8:
        score += 1; notes.append("Length 8–11 — bare minimum")
    else:
        notes.append("Under 8 characters — far too short")
    for pattern, label in [(r"[a-z]", "lowercase"), (r"[A-Z]", "uppercase"),
                           (r"\d", "digits"), (r"[^A-Za-z0-9]", "symbols")]:
        if re.search(pattern, pw):
            score += 1
        else:
            notes.append(f"No {label}")
    if pw.lower() in COMMON or any(c in pw.lower() for c in COMMON):
        score = 0
        notes.append("Contains a KNOWN common password — attackers try these first")
    if re.search(r"(.)\1\1", pw):
        score -= 1; notes.append("Repeated characters (aaa, 111) shrink the search")
    # Rough entropy estimate: pool size ^ length, in bits.
    pool = 0
    if re.search(r"[a-z]", pw): pool += 26
    if re.search(r"[A-Z]", pw): pool += 26
    if re.search(r"\d", pw): pool += 10
    if re.search(r"[^A-Za-z0-9]", pw): pool += 32
    entropy = int(len(pw) * math.log2(pool)) if pool else 0
    verdict = ("STRONG" if score >= 6 else "OK" if score >= 4
               else "WEAK" if score >= 2 else "CRITICAL")
    return verdict, entropy, notes


def main():
    for pw in TEST_PASSWORDS:
        verdict, entropy, notes = grade(pw)
        print(f"{pw!r:<28} {verdict:<9} ~{entropy} bits of entropy")
        for note in notes:
            print(f"    - {note}")
        print()


if __name__ == "__main__":
    main()
