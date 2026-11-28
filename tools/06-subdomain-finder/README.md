# 06 — Subdomain Finder

**What it does:** Tries a wordlist of common names in front of your domain (mail., dev., test. …) and reports which ones exist in DNS.

**What it teaches:** DNS resolution and wordlist enumeration — and why forgotten subdomains are a classic way in.

## Usage

```bash
python3 06_subdomain_finder.py
```

Edit CONFIG (a domain you own). Forgotten subdomains of your own sites are exactly what this is for.

Every script has a **CONFIG block** at the top — fill in your own info where it says, save, and run. Defaults point at your own machine (127.0.0.1) or your own network wherever a target is needed.

## ⚖️ The one rule

**Your machines. Your network. Your websites.** Only run this against systems you own or have written permission to test. That is not fine print — it is the whole profession.

---

*From **Python Tools for Hackers** by [Hackbydoing Academy](https://hackbydoing.com) — learn to build this tool from scratch, step by step, in the course. Standalone course: [beacons.ai/learn2cyber](https://beacons.ai/learn2cyber).*
