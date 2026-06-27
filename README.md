# DackNet-Ops Dashboard

```
██████╗  █████╗  ██████╗██╗  ██╗███╗   ██╗███████╗████████╗      ██████╗ ██████╗ ███████╗
██╔══██╗██╔══██╗██╔════╝██║ ██╔╝████╗  ██║██╔════╝╚══██╔══╝     ██╔═══██╗██╔══██╗██╔════╝
██║  ██║███████║██║     █████╔╝ ██╔██╗ ██║█████╗     ██║        ██║   ██║██████╔╝███████╗
██║  ██║██╔══██║██║     ██╔═██╗ ██║╚██╗██║██╔══╝     ██║        ██║   ██║██╔═══╝ ╚════██║
██████╔╝██║  ██║╚██████╗██║  ██╗██║ ╚████║███████╗   ██║        ╚██████╔╝██║     ███████║
╚═════╝ ╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚═╝  ╚═══╝╚══════╝   ╚═╝         ╚═════╝ ╚═╝     ╚══════╝
                          HACK • DEFEND • DOMINATE
```

> **Operative:** Owen  
> **Contact:** dacknet4631@gmail.com  
> **Website:** https://dacknetops.github.io/DackNet-Ops_Official_Website/

---

## Requirements

- Python 3.8+
- pip

## Install & Run

```bash
# Clone or download
git clone https://github.com/dacknetops/dacknet-ops-dashboard.git
cd dacknet-ops-dashboard

# Install dependencies
pip install rich psutil

# Run the dashboard
python dacknet_ops.py
```

**Default password:** `dacknet@4631`

---

## Features

| # | Feature | Description |
|---|---------|-------------|
| 1 | **Dashboard & System Intelligence** | Full system info — OS, CPU, RAM, disk, uptime |
| 2 | **Website Visitor Notifications** | Monitors dacknetops website availability + simulated visitor feed |
| 3 | **Vulnerability Alerts Feed** | Live alert table updated every 2 seconds |
| 4 | **Live Alert Ticker** | Real-time scrolling vulnerability ticker |
| 5 | **Link Intelligence Scanner** | Paste any URL — HTTPS, redirect, pattern & reachability check |
| 6 | **GitHub Tool Explorer** | Fetches all public DackNet-Ops repos via GitHub API |
| 7 | **Interactive Terminal** | Built-in commands + shell passthrough with `!cmd` |
| 8 | **Company Information** | Full company brief, services, values |

---

## Terminal Commands (inside Interactive Terminal)

```
help           Show all commands
sysinfo        System details
netstat        Network interface matrix
alerts         Last 10 vulnerability alerts
scan <url>     Scan a URL for legitimacy
ping <host>    Ping a host (3 packets)
whois <domain> Domain DNS lookup
clear          Clear screen
about          About DackNet-Ops
exit           Return to main menu
!<cmd>         Run any shell command directly
```

---

## Network Radar

Shows all connected interfaces with:
- IPv4 / IPv6 addresses
- MAC address
- Interface type (Ethernet, WiFi, Loopback, Bluetooth)
- Up/Down status & speed

---

## Colors

Matches the DackNet-Ops brand:
- `#39FF14` — Neon Green (accent)
- `#000000` — Deep Black (background)
- `#FFFFFF` — White (primary text)

---

## License

Private — DackNet-Ops Internal Use  
Operative: Owen | dacknet4631@gmail.com
