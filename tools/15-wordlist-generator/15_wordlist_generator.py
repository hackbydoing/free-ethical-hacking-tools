#!/usr/bin/env python3
"""
TOOL 15 — WORDLIST GENERATOR
Builds targeted wordlists from base words: case variants, year and
symbol suffixes, and leetspeak — for testing YOUR OWN lab passwords.

LAB RULE: Wordlists are for auditing systems you own. Full stop.

HOW TO USE: fill in CONFIG, then run:  python3 15_wordlist_generator.py
"""
import itertools

# ================= CONFIG — FILL IN YOUR INFO =================
BASE_WORDS = ["sunset", "kingman", "vex"]
SUFFIXES = ["", "1", "12", "123", "!", "2023", "2024", "2025", "2026"]
MAKE_LEET = True            # also add p@55w0rd-style variants
OUTPUT = "wordlist.txt"
MAX_WORDS = 20000           # safety cap — wordlists explode fast
# ===============================================================

LEET = str.maketrans({"a": "4", "e": "3", "i": "1", "o": "0", "s": "5"})


def variants(word):
    yield word
    yield word.capitalize()
    yield word.upper()
    if MAKE_LEET:
        yield word.translate(LEET)
        yield word.capitalize().translate(LEET)


def main():
    words = set()
    for base in BASE_WORDS:
        for variant in variants(base):
            for suffix in SUFFIXES:
                words.add(variant + suffix)
                if len(words) >= MAX_WORDS:
                    break
    words = sorted(words)[:MAX_WORDS]
    with open(OUTPUT, "w") as fh:
        fh.write("\n".join(words) + "\n")
    print(f"Wrote {len(words)} words to {OUTPUT}")
    print("Preview:", ", ".join(words[:8]), "…")
    print("\nNotice what happened: 3 base words became "
          f"{len(words)} guesses. That is why 'Sunset2024!' falls instantly.")


if __name__ == "__main__":
    main()
