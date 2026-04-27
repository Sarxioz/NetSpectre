# 📡 NetSpectre

NetSpectre is a lightweight Python LAN scanner that discovers devices connected to your local network using ARP scanning.

---

# ⚡ Features

- Fast ARP network scanning
- Device detection (IP + MAC)
- Hostname resolution (if available)
- Device type guessing (Apple / Samsung / Windows / IoT)
- Live scanning mode (real-time monitoring)
- New device detection alerts
- JSON export support
- CLI-based interface

---

# 🧠 How It Works

NetSpectre sends ARP requests on the local subnet and collects responses from active devices. It then:
- Reads IP + MAC addresses
- Tries hostname lookup
- Infers device type using MAC prefixes

---

# 📦 Installation

```bash
pip install -r requirements.txt
