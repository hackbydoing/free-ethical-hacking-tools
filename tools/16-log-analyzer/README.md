# 16 — Log File Analyzer

**What it does:** Reads a web server access log and answers the defender's first questions: who showed up most, what did they ask for, who got errors or was poking around.

**What it teaches:** Regex log parsing and spotting suspicious requests (../, .env, wp-admin probes) in real traffic.

## Usage

```bash
python3 16_log_analyzer.py
```

Edit CONFIG (your server's log file).

Every script has a **CONFIG block** at the top — fill in your own info where it says, save, and run. Defaults point at your own machine (127.0.0.1) or your own network wherever a target is needed.

## ⚖️ The one rule

**Your machines. Your network. Your websites.** Only run this against systems you own or have written permission to test. That is not fine print — it is the whole profession.

---

*From **Python Tools for Hackers** by [Hackbydoing Academy](https://hackbydoing.com) — learn to build this tool from scratch, step by step, in the course. Standalone course: [beacons.ai/learn2cyber](https://beacons.ai/learn2cyber).*
