# 🛡️ PandaGuard – Live Network & Firewall Traffic Visualizer

**English version:** [README.en.md](README.en.md)

PandaGuard ist ein leichtgewichtiges Echtzeit-Dashboard zur Visualisierung von Netzwerkverkehr und blockierten Firewall-Events. Eingehende Syslog-Nachrichten werden über UDP empfangen, per WebSocket an das Frontend gestreamt und auf einem HTML5-Canvas als lebendiger Live-Flow dargestellt.

Das Projekt entstand als praxisnahes Homelab- und Lernprojekt, um Netzwerk-Events und Firewall-Blocks visuell sofort greifbar zu machen – ganz ohne schwerfälliges Monitoring-Setup.

---

## ✨ Features

- ⚡ **Echtzeit-Visualisierung:** Animierte Darstellung von erlaubtem (grün) und blockiertem (rot) Netzwerkverkehr direkt auf einem HTML5-Canvas
- 🔄 **Live-WebSocket-Stream:** Neue Events werden ohne Neuladen der Seite sofort vom Backend ins Dashboard übertragen
- 📡 **UDP-Syslog-Listener:** Lauscht standardmässig auf `0.0.0.0:5514` für echte Firewall-/Router-Logs oder eigene Testpakete
- 🧪 **Integrierter Demo-Modus:** Eingebauter Traffic-Generator, damit das Dashboard sofort zum Ausprobieren und Vorführen läuft
- 🔍 **Live-Log-Inspector:** Zeigt eingehende Events direkt in der Seitenleiste übersichtlich an
- 🧩 **Minimalistisches Setup:** Läuft lokal mit Python, FastAPI und einer einzigen `index.html`

---

## 🏗️ Architektur & Datenfluss

1. **Syslog-Quelle / Demo-Generator** → sendet Events per UDP an Port `5514`
2. **Backend (`server.py`)** → FastAPI-Server + WebSocket-Endpunkt auf Port `8000`
3. **Frontend (`index.html`)** → HTML5-Canvas & Live-Log-Inspector im Browser (`ws://localhost:8000/ws`)

---

## 🚀 Installation & Start

### 1. Repository klonen
```bash
git clone [https://github.com/letscrypt-ozhn/pandaguard.git](https://github.com/letscrypt-ozhn/pandaguard.git)
cd pandaguard
```

### 2. Abhängigkeiten installieren (`requirements.txt`)
```text
fastapi
uvicorn
websockets
```

```bash
pip install -r requirements.txt
```

### 3. Server starten
```bash
python server.py
```

Danach die Datei **`index.html`** im Browser öffnen. Das Dashboard verbindet sich automatisch mit `ws://localhost:8000/ws`.

---

## 🎯 Echte Syslog-Events testen

Während `server.py` läuft, kannst du in einem zweiten Terminal ein einzelnes blockiertes Testpaket senden:

```bash
python -c "import socket; s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM); s.sendto(b'BLOCK SRC=203.0.113.77 DST=192.168.10.50 DPT=445 PROTO=TCP', ('127.0.0.1', 5514))"
```

Für **echten Homelab-Traffic** kannst du in deinem Router oder deiner Firewall (z. B. OPNsense, pfSense, UniFi) unter **Remote Syslog** die IP-Adresse deines PCs und **UDP Port `5514`** eintragen.

---

## ⚙️ Demo-Modus umschalten

In der `server.py` lässt sich der Demo-Generator über das entsprechende Flag ausschalten (`False`), wenn du ausschliesslich echte eingehende UDP-Syslogs anzeigen möchtest.

---

## 📄 Lizenz

Dieses Projekt steht unter der **MIT-Lizenz** – frei nutzbar für eigene Tests, Homelabs und Anpassungen.
