# 15 — Wordlist Generator

**What it does:** Builds targeted wordlists from base words: case variants, year and symbol suffixes, and leetspeak.

**What it teaches:** How targeted wordlists are built — and why your pet's name plus a year is not a password strategy. Includes a safety cap, because wordlists explode fast.

## Usage

```bash
python3 15_wordlist_generator.py
```

Edit CONFIG (base words, suffixes, leet on/off). For auditing systems you own. Full stop.

Every script has a **CONFIG block** at the top — fill in your own info where it says, save, and run. Defaults point at your own machine (127.0.0.1) or your own network wherever a target is needed.

## ⚖️ The one rule

**Your machines. Your network. Your websites.** Only run this against systems you own or have written permission to test. That is not fine print — it is the whole profession.

---

*From **Python Tools for Hackers** by [Hackbydoing Academy](https://hackbydoing.com) — learn to build this tool from scratch, step by step, in the course. Standalone course: [beacons.ai/learn2cyber](https://beacons.ai/learn2cyber).*
