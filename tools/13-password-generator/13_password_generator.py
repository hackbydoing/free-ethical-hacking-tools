#!/usr/bin/env python3
"""
TOOL 13 — PASSWORD GENERATOR
Makes genuinely random passwords and passphrases using Python's
`secrets` module — the one built for exactly this job.

HOW TO USE: fill in CONFIG, then run:  python3 13_password_generator.py
"""
import secrets
import string

# ================= CONFIG — FILL IN YOUR INFO =================
HOW_MANY = 5                # passwords to print
LENGTH = 16                 # characters per password (16+ is the sweet spot)
WORDS = ["correct", "horse", "battery", "staple", "purple", "monkey",
         "dolphin", "rocket", "waffle", "sunset", "keyboard", "lantern"]
PASSPHRASE_WORDS = 4        # words per passphrase
# ===============================================================


def make_password(length):
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
    # Guarantee one of each kind, then fill the rest randomly.
    chars = [secrets.choice(string.ascii_lowercase),
             secrets.choice(string.ascii_uppercase),
             secrets.choice(string.digits),
             secrets.choice("!@#$%^&*")]
    chars += [secrets.choice(alphabet) for _ in range(length - 4)]
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


def make_passphrase(count):
    return "-".join(secrets.choice(WORDS) for _ in range(count))


def main():
    print(f"{HOW_MANY} random passwords ({LENGTH} characters):")
    for _ in range(HOW_MANY):
        print("  " + make_password(LENGTH))
    print(f"\nPassphrase style ({PASSPHRASE_WORDS} words — long beats weird):")
    for _ in range(3):
        print("  " + make_passphrase(PASSPHRASE_WORDS))
    print("\nStore them in a password manager — never in a text file.")


if __name__ == "__main__":
    main()
