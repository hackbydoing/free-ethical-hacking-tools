# 22 — Wi-Fi Scanner

**What it does:** Lists the Wi-Fi networks your machine can hear: names, signal strength, channel, and what kind of lock each one uses.

**What it teaches:** Wireless encryption types (open / WPA2 / WPA3) and reading your neighbourhood's security posture. Listening is passive — this tool connects to nothing.

## Usage

```bash
python3 22_wifi_scanner.py
```

Linux with NetworkManager's nmcli (standard on Kali/Ubuntu). Edit CONFIG to filter open-only or weak signals.

Every script has a **CONFIG block** at the top — fill in your own info where it says, save, and run. Defaults point at your own machine (127.0.0.1) or your own network wherever a target is needed.

## ⚖️ The one rule

**Your machines. Your network. Your websites.** Only run this against systems you own or have written permission to test. That is not fine print — it is the whole profession.

---

*From **Python Tools for Hackers** by [Hackbydoing Academy](https://hackbydoing.com) — learn to build this tool from scratch, step by step, in the course. Standalone course: [beacons.ai/learn2cyber](https://beacons.ai/learn2cyber).*
