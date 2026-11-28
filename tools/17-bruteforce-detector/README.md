# 17 — Brute-Force Detector

**What it does:** Reads your server's login log (auth.log) and raises the alarm when one address fails to log in over and over.

**What it teaches:** Defense in code: threshold alerting and the fingerprint of a password-guessing attack in progress.

## Usage

```bash
python3 17_bruteforce_detector.py
```

Edit CONFIG (your auth.log, alert threshold). A defense tool — build the alarm, not the attack.

Every script has a **CONFIG block** at the top — fill in your own info where it says, save, and run. Defaults point at your own machine (127.0.0.1) or your own network wherever a target is needed.

## ⚖️ The one rule

**Your machines. Your network. Your websites.** Only run this against systems you own or have written permission to test. That is not fine print — it is the whole profession.

---

*From **Python Tools for Hackers** by [Hackbydoing Academy](https://hackbydoing.com) — learn to build this tool from scratch, step by step, in the course. Standalone course: [beacons.ai/learn2cyber](https://beacons.ai/learn2cyber).*
