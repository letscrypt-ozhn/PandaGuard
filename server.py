import asyncio
import json
import random
import re
from typing import Set
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
import uvicorn

app = FastAPI(title="PandaGuard Homelab Server")

# Verbundene Dashboard-Clients
clients: Set[WebSocket] = set()

# Beispiel-Quellen und Ziele für den Demo-Modus (falls kein Syslog ankommt)
DEMO_SOURCES = [
    ("WAN", "185.220.101.4"),
    ("LAN", "192.168.10.12"),
    ("IOT", "192.168.40.55"),
    ("LAN", "192.168.20.10"),
    ("LAN", "192.168.1.100"),
    ("WAN", "192.168.1.1"),
]
DEMO_DESTS = ["1.1.1.1", "140.82.113.3", "192.168.10.50", "192.168.10.99"]
DEMO_THREATS = [
    (445, "TCP", "SMB Probe Blocked"),
    (22, "TCP", "Brute Force Denied"),
    (3389, "TCP", "RDP Scan Dropped"),
    (53, "UDP", "Anomaly Intercepted"),
    (443, "TCP", "Threat Feed Match"),
]

def parse_syslog_line(raw: str) -> dict:
    """Extrahiert Firewall-Felder aus UniFi/OPNsense/iptables Syslog-Zeilen."""
    text = raw.strip()
    lower = text.lower()
    blocked = any(k in lower for k in ["block", "drop", "deny", "reject"])

    src_match = re.search(r"SRC=([0-9.]+)", text)
    dst_match = re.search(r"DST=([0-9.]+)", text)
    dpt_match = re.search(r"DPT=([0-9]+)", text)
    proto_match = re.search(r"PROTO=([A-Za-z]+)", text)

    src_ip = src_match.group(1) if src_match else "185.220.101.4"
    dst_ip = dst_match.group(1) if dst_match else "192.168.10.50"
    port = int(dpt_match.group(1)) if dpt_match else (445 if blocked else 443)
    proto = proto_match.group(1).upper() if proto_match else "TCP"

    if src_ip.startswith("192.168.40."):
        iface = "IOT"
    elif src_ip.startswith("192.168.") or src_ip.startswith("10."):
        iface = "LAN"
    else:
        iface = "WAN"

    return {
        "source": "syslog",
        "blocked": blocked,
        "iface": iface,
        "src_ip": src_ip,
        "dst_ip": dst_ip,
        "port": port,
        "proto": proto,
        "reason": "Syslog Firewall Drop" if blocked else "Syslog Allowed",
    }

async def broadcast(event: dict):
    """Sendet ein normalisiertes Event an alle verbundenen Browser."""
    if not clients:
        return
    payload = json.dumps(event)
    dead = []
    for ws in clients:
        try:
            await ws.send_text(payload)
        except Exception:
            dead.append(ws)
    for ws in dead:
        clients.discard(ws)

class SyslogProtocol(asyncio.DatagramProtocol):
    """UDP-Syslog-Listener auf Port 5514."""
    def datagram_received(self, data, addr):
        try:
            line = data.decode("utf-8", errors="ignore")
            event = parse_syslog_line(line)
            asyncio.create_task(broadcast(event))
        except Exception as exc:
            print(f"[Syslog] Parse error: {exc}")

async def demo_generator():
    """Erzeugt Demo-Events, wenn Clients verbunden sind."""
    while True:
        await asyncio.sleep(0.45)
        if not clients:
            continue
        iface, src_ip = random.choice(DEMO_SOURCES)
        dst_ip = random.choice(DEMO_DESTS)
        blocked = random.random() < 0.34
        if blocked:
            port, proto, reason = random.choice(DEMO_THREATS)
        else:
            port = random.choice([443, 53, 445, 22])
            proto = "UDP" if port == 53 else "TCP"
            reason = "Policy Allowed"

        await broadcast({
            "source": "backend-demo",
            "blocked": blocked,
            "iface": iface,
            "src_ip": src_ip,
            "dst_ip": dst_ip,
            "port": port,
            "proto": proto,
            "reason": reason,
        })

@app.on_event("startup")
async def startup_event():
    loop = asyncio.get_running_loop()
    try:
        await loop.create_datagram_endpoint(
            lambda: SyslogProtocol(),
            local_addr=("0.0.0.0", 5514),
        )
        print("[PandaGuard] UDP Syslog Listener aktiv auf 0.0.0.0:5514")
    except OSError as exc:
        print(f"[PandaGuard] Syslog Port 5514 nicht gebunden: {exc}")
    # Demo-Modus wieder aktiv (parallel zum echten UDP-Syslog-Listener auf Port 5514)
    asyncio.create_task(demo_generator())
    print("[PandaGuard] Modus: DEMO + ECHTER SYSLOG-TRAFFIC")
    print("[PandaGuard] WebSocket bereit unter ws://localhost:8000/ws")

@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()
    clients.add(ws)
    try:
        while True:
            # Hält die Verbindung offen
            await ws.receive_text()
    except WebSocketDisconnect:
        clients.discard(ws)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)