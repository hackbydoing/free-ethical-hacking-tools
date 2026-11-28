# 08 — DNS Recon Tool

**What it does:** Reads a domain's public DNS records: where the site lives (A), who handles its email (MX), and its anti-spoofing settings (SPF/DMARC).

**What it teaches:** DNS record types and how SPF/DMARC protect a domain from being impersonated.

## Usage

```bash
python3 08_dns_recon.py
```

Needs one free library: `pip install dnspython`. DNS records are public by design — practise on your own domains.

Every script has a **CONFIG block** at the top — fill in your own info where it says, save, and run. Defaults point at your own machine (127.0.0.1) or your own network wherever a target is needed.

## ⚖️ The one rule

**Your machines. Your network. Your websites.** Only run this against systems you own or have written permission to test. That is not fine print — it is the whole profession.

---

*From **Python Tools for Hackers** by [Hackbydoing Academy](https://hackbydoing.com) — learn to build this tool from scratch, step by step, in the course. Standalone course: [beacons.ai/learn2cyber](https://beacons.ai/learn2cyber).*
