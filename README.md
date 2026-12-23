🛡️ PandaGuard – Live Network & Firewall Traffic Visualizer

PandaGuard ist ein leichtgewichtiges Echtzeit-Dashboard zur Visualisierung von Netzwerkverkehr und blockierten Firewall-Events. Eingehende Syslog-Nachrichten werden über UDP empfangen, per WebSocket an das Frontend gestreamt und auf einem HTML5-Canvas als Live-Flow dargestellt.
✨ Features

    ⚡ Echtzeit-Visualisierung von erlaubtem und blockiertem Netzwerkverkehr (HTML5 Canvas)

    🔄 Live-WebSocket-Stream ohne Neuladen der Seite

    📡 UDP-Syslog-Listener auf Port 5514

    🧪 Demo-Modus für Vorführungen und Tests

🚀 Installation & Start

    Abhängigkeiten installieren: pip install -r requirements.txt

    Server starten: python server.py

    index.html im Browser öffnen (verbindet sich mit ws://localhost:8000/ws)

🎯 Test-Event senden

python -c "import socket; s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM); s.sendto(b'BLOCK SRC=203.0.113.77 DST=192.168.10.50 DPT=445 PROTO=TCP', ('127.0.0.1', 5514))"
