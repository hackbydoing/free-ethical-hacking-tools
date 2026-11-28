# 04 — ARP Network Scanner

**What it does:** Lists every device on your local network with IP + MAC address, and guesses the maker from the MAC prefix.

**What it teaches:** How ARP works, what a MAC address is, OUI vendor prefixes, and reading your system's ARP table. Pure standard library.

## Usage

```bash
python3 04_arp_scanner.py
```

Edit CONFIG (your subnet). The "who is in my house?" list.

Every script has a **CONFIG block** at the top — fill in your own info where it says, save, and run. Defaults point at your own machine (127.0.0.1) or your own network wherever a target is needed.

## ⚖️ The one rule

**Your machines. Your network. Your websites.** Only run this against systems you own or have written permission to test. That is not fine print — it is the whole profession.

---

*From **Python Tools for Hackers** by [Hackbydoing Academy](https://hackbydoing.com) — learn to build this tool from scratch, step by step, in the course. Standalone course: [beacons.ai/learn2cyber](https://beacons.ai/learn2cyber).*
