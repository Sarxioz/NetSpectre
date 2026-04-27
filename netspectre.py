from scapy.all import ARP, Ether, srp
import socket
import json
import time


# ----------------------------
# Device fingerprinting
# ----------------------------
def guess_device(mac):
    mac = mac.upper()

    if mac.startswith(("A4", "AC", "3C", "40", "34")):
        return "Apple Device (iPhone / Mac)"
    elif mac.startswith(("F4", "B8", "A0", "C8", "D8")):
        return "Samsung / Android"
    elif mac.startswith(("00", "10", "18", "1C", "28")):
        return "Windows / PC"
    else:
        return "Unknown / IoT"


# ----------------------------
# Hostname lookup
# ----------------------------
def get_hostname(ip):
    try:
        return socket.gethostbyaddr(ip)[0]
    except:
        return "Unknown"


# ----------------------------
# Scan network
# ----------------------------
def scan(ip_range):
    arp = ARP(pdst=ip_range)
    ether = Ether(dst="ff:ff:ff:ff:ff:ff")
    packet = ether / arp

    result = srp(packet, timeout=2, verbose=0)[0]

    devices = []

    for _, recv in result:
        devices.append({
            "ip": recv.psrc,
            "mac": recv.hwsrc,
            "hostname": get_hostname(recv.psrc),
            "type": guess_device(recv.hwsrc)
        })

    return devices


# ----------------------------
# Display results
# ----------------------------
def show(devices):
    print("\n===================================")
    print("         NETSPECTRE SCAN")
    print("===================================\n")

    for d in devices:
        print(f"IP       : {d['ip']}")
        print(f"MAC      : {d['mac']}")
        print(f"HOSTNAME : {d['hostname']}")
        print(f"DEVICE   : {d['type']}")
        print("-----------------------------------")


# ----------------------------
# Export JSON
# ----------------------------
def export(devices):
    with open("scan.json", "w") as f:
        json.dump(devices, f, indent=4)

    print("\n[+] Exported to scan.json")


# ----------------------------
# Live scan mode
# ----------------------------
def live_scan(ip_range, delay=5):
    previous = set()

    print("\n[+] Live mode started...\n")

    while True:
        devices = scan(ip_range)
        current = set(d["ip"] for d in devices)

        new = current - previous

        if new:
            print("\n⚠ NEW DEVICE DETECTED:")
            for d in devices:
                if d["ip"] in new:
                    print(f"{d['ip']} → {d['type']}")

        show(devices)

        previous = current
        time.sleep(delay)


# ----------------------------
# Main
# ----------------------------
if __name__ == "__main__":

    print("""
 _   _      _   _                 _            
| \ | | ___| |_(_)_ __   ___  ___| |_ ___ _ __ 
|  \| |/ _ \ __| | '_ \ / _ \/ __| __/ _ \ '__|
| |\  |  __/ |_| | | | |  __/ (__| ||  __/ |   
|_| \_|\___|\__|_|_| |_|\___|\___|\__\___|_|   

        NetSpectre - LAN Scanner
    """)

    ip_range = input("Enter IP range (e.g. 192.168.1.1/24): ")
    mode = input("Mode (1=scan, 2=live): ")

    if mode == "1":
        devices = scan(ip_range)
        show(devices)
        export(devices)

    elif mode == "2":
        live_scan(ip_range)

    else:
        print("Invalid mode.")
