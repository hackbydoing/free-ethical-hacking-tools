# 21 — MAC Address Changer

**What it does:** Changes the hardware address your network card presents — the trick behind "the hotel Wi-Fi remembered my laptop".

**What it teaches:** What a MAC address is and how networks use it. Safe by design: the script PRINTS the commands and only runs them with --apply AND sudo.

## Usage

```bash
python3 21_mac_changer.py
```

Preview by default; `sudo python3 21_mac_changer.py --apply` to actually change it. Your own machine, your own card.

Every script has a **CONFIG block** at the top — fill in your own info where it says, save, and run. Defaults point at your own machine (127.0.0.1) or your own network wherever a target is needed.

## ⚖️ The one rule

**Your machines. Your network. Your websites.** Only run this against systems you own or have written permission to test. That is not fine print — it is the whole profession.

---

*From **Python Tools for Hackers** by [Hackbydoing Academy](https://hackbydoing.com) — learn to build this tool from scratch, step by step, in the course. Standalone course: [beacons.ai/learn2cyber](https://beacons.ai/learn2cyber).*
