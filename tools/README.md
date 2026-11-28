# The 25 Tools — Index

| # | Tool | What it does |
|---|------|--------------|
| 01 | [Port Scanner](01-port-scanner/) | Knocks on a machine's ports and reports which ones are open, with plain-English service names. |
| 02 | [Banner Grabber](02-banner-grabber/) | Connects to a service and reads its banner — the greeting that usually announces the software and version. |
| 03 | [Host Discovery Sweep](03-host-discovery/) | Finds which addresses on your network are alive, using ping with a fast TCP-knock fallback. |
| 04 | [ARP Network Scanner](04-arp-scanner/) | Lists every device on your local network with IP + MAC address, and guesses the maker from the MAC prefix. |
| 05 | [Packet Sniffer](05-packet-sniffer/) | Watches packets fly past your machine and prints a plain-English summary: who talked to whom, on which port, using which protocol. |
| 06 | [Subdomain Finder](06-subdomain-finder/) | Tries a wordlist of common names in front of your domain (mail., dev., test. …) and reports which ones exist in DNS. |
| 07 | [Directory Finder](07-directory-finder/) | Asks your own website for common paths (/admin, /backup, /robots.txt …) and reports which ones answer. |
| 08 | [DNS Recon Tool](08-dns-recon/) | Reads a domain's public DNS records: where the site lives (A), who handles its email (MX), and its anti-spoofing settings (SPF/DMARC). |
| 09 | [HTTP Security Header Checker](09-header-checker/) | Asks your website for its security headers and grades what is missing, explaining each one in plain words. |
| 10 | [SSL Certificate Checker](10-ssl-checker/) | Inspects a site's certificate: who issued it, which names it covers, and how many days until it expires. |
| 11 | [Hash Generator & Identifier](11-hash-tool/) | Makes a hash (fingerprint) of any text or file, and takes an educated guess at what produced a mystery hash. |
| 12 | [Hash Cracker (Lab Edition)](12-hash-cracker/) | Tries every word in a wordlist against lab hashes you made yourself, proving on your own data why weak passwords fall in seconds. |
| 13 | [Password Generator](13-password-generator/) | Makes genuinely random passwords and passphrases using Python's `secrets` module — the one built for exactly this job. |
| 14 | [Password Strength Auditor](14-password-auditor/) | Grades a password the way an attacker sees it: length, variety, and whether it appears in lists of known/common passwords. |
| 15 | [Wordlist Generator](15-wordlist-generator/) | Builds targeted wordlists from base words: case variants, year and symbol suffixes, and leetspeak. |
| 16 | [Log File Analyzer](16-log-analyzer/) | Reads a web server access log and answers the defender's first questions: who showed up most, what did they ask for, who got errors or was poking around. |
| 17 | [Brute-Force Detector](17-bruteforce-detector/) | Reads your server's login log (auth.log) and raises the alarm when one address fails to log in over and over. |
| 18 | [File Integrity Monitor](18-file-integrity/) | Fingerprints (SHA-256) every file in a folder you care about. Run it again later and it reports exactly what changed, appeared, or vanished. |
| 19 | [Website Change Monitor](19-website-monitor/) | Visits your website, fingerprints the page, and keeps the fingerprint — so a defacement, injected junk, or a vanished page gets noticed fast. |
| 20 | [Email Header Analyzer](20-email-header-analyzer/) | Reads an email's hidden travel diary (its headers): the real path the mail took, and whether it passed SPF, DKIM, and DMARC. |
| 21 | [MAC Address Changer](21-mac-changer/) | Changes the hardware address your network card presents — the trick behind "the hotel Wi-Fi remembered my laptop". |
| 22 | [Wi-Fi Scanner](22-wifi-scanner/) | Lists the Wi-Fi networks your machine can hear: names, signal strength, channel, and what kind of lock each one uses. |
| 23 | [TCP Client/Server Chat](23-tcp-chat/) | Two small programs that talk to each other over a socket — the "hello world" of network programming. |
| 24 | [System Info & Process Monitor](24-system-monitor/) | A health report for your machine: system facts, the hungriest processes, and listening network ports. |
| 25 | [Vulnerability Banner Checker](25-vuln-banner-checker/) | Grabs the banners on your servers, compares the versions against a table of known-bad releases, and prints the patch guidance for anything that matches. |

Every tool is a single standalone Python file with a **CONFIG block** at the top: fill in your own info, save, run. See the [main README](../README.md) for the quick-start and the one rule (your own systems only).
