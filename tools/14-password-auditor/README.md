# 14 — Password Strength Auditor

**What it does:** Grades a password the way an attacker sees it: length, variety, and whether it appears in lists of known/common passwords.

**What it teaches:** How strength is really judged — and why one leaked-list match undoes everything else.

## Usage

```bash
python3 14_password_auditor.py
```

Practice passwords only — never type a real one into any script, including this one.

Every script has a **CONFIG block** at the top — fill in your own info where it says, save, and run. Defaults point at your own machine (127.0.0.1) or your own network wherever a target is needed.

## ⚖️ The one rule

**Your machines. Your network. Your websites.** Only run this against systems you own or have written permission to test. That is not fine print — it is the whole profession.

---

*From **Python Tools for Hackers** by [Hackbydoing Academy](https://hackbydoing.com) — learn to build this tool from scratch, step by step, in the course. Standalone course: [beacons.ai/learn2cyber](https://beacons.ai/learn2cyber).*
