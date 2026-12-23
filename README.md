PandaGuard 🛡️🐼

PandaGuard ist ein leichtgewichtiges Echtzeit-Dashboard zur Visualisierung von Netzwerkverkehr und blockierten Firewall-Events. Erlaubte Pakete fließen durch die animierte Firewall-Barriere, während blockierte Pakete abprallen und herunterfallen.

✨ Features

Live Traffic Flow & Inline Shield: HTML5-Canvas-Visualisierung mit animierter Firewall-Barriere und Gravity-Drop-Effekt für geblockte Pakete

Asynchrones Backend: FastAPI + WebSocket (ws://localhost:8000/ws)

UDP-Syslog-Listener: Lauscht auf Port 5514 für Firewall-Logs (z. B. UniFi, OPNsense, pfSense, iptables)

Integrierter Demo-Modus: Läuft sofort zum Testen und Präsentieren – auch ohne echte Syslog-Quelle

Echtzeit-Filter & Log Inspector: Filtere nach Interface (WAN, LAN, IoT VLAN), Port, Protokoll oder einzelnen Nodes

🚀 Schnellstart (Lokal ausführen)

1. Repository klonen

git clone https://github.com/<DEIN-USERNAME>/pandaguard.git
cd pandaguard


2. Abhängigkeiten installieren

pip install -r requirements.txt


3. Backend starten

python server.py


Danach läuft:

WebSocket: ws://localhost:8000/ws

UDP Syslog Listener: 0.0.0.0:5514

4. Dashboard öffnen

Öffne die Datei index.html einfach per Doppelklick im Browser (oder über einen lokalen Webserver).

🧪 Echtes UDP-Syslog-Testpaket senden

Während server.py läuft, kannst du in einem zweiten Terminal ein echtes UDP-Syslog-Paket an Port 5514 senden:

python -c "import socket; s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM); s.sendto(b'BLOCK SRC=203.0.113.77 DST=192.168.10.50 DPT=445 PROTO=TCP', ('127.0.0.1', 5514))"


Im Dashboard erscheint sofort ein blockiertes rotes Paket (203.0.113.77 → 192.168.10.50, 445/TCP).

⚙️ Demo-Modus deaktivieren (nur echte Syslogs)

Öffne server.py und kommentiere folgende Zeile in startup_event() aus:

# asyncio.create_task(demo_generator())


Anschließend server.py neu starten.

📄 Lizenz

MIT License – frei nutzbar und anpassbar für eigene Homelab-Projekte.
