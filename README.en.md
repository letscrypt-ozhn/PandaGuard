# 🏴󠁧󠁢󠁥󠁮󠁧󠁿 🛡️ PandaGuard – Live Network & Firewall Traffic Visualizer

**🇩🇪 Deutsche Version:** [README.md](README.md)

PandaGuard is a lightweight real-time dashboard for visualizing network traffic and blocked firewall events. Incoming syslog messages are received over UDP, streamed to the frontend via WebSocket, and rendered as a live flow on an HTML5 canvas.

This project was built as a hands-on homelab and learning tool to make network events and firewall blocks immediately visible without needing a heavy monitoring stack.

---

## ✨ Features

- ⚡ **Real-time visualization:** Animated display of allowed (green) and blocked (red) network traffic directly on an HTML5 canvas
- 🔄 **Live WebSocket stream:** Events are pushed directly from the backend to the dashboard without reloading the page
- 📡 **UDP syslog listener:** Listens on `0.0.0.0:5514` by default for real firewall/router logs or custom test packets
- 🧪 **Built-in demo mode:** Integrated traffic generator so the dashboard can be previewed or demonstrated right away
- 🔍 **Live log inspector:** Displays incoming events clearly in the side panel
- 🧩 **Minimal setup:** Runs locally with Python, FastAPI, and a single `index.html` file

---

## 🏗️ Architecture & Data Flow

1. **Syslog source / Demo generator** → sends events via UDP to port `5514`
2. **Backend (`server.py`)** → FastAPI server + WebSocket endpoint on port `8000`
3. **Frontend (`index.html`)** → HTML5 canvas & live log inspector in the browser (`ws://localhost:8000/ws`)

---

## 🚀 Installation & Usage

### 1. Clone the repository
```bash
git clone https://github.com/letscrypt-ozhn/pandaguard.git
cd pandaguard
```

### 2. Install dependencies (`requirements.txt`)
```text
fastapi
uvicorn
websockets
```

```bash
pip install -r requirements.txt
```

### 3. Start the server
```bash
python server.py
```

Then simply open **`index.html`** in your browser. The dashboard automatically connects to `ws://localhost:8000/ws`.

---

## 🎯 Testing with a Custom Syslog Event

While `server.py` is running, send a single blocked test packet from a second terminal:

```bash
python -c "import socket; s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM); s.sendto(b'BLOCK SRC=203.0.113.77 DST=192.168.10.50 DPT=445 PROTO=TCP', ('127.0.0.1', 5514))"
```

For **real homelab traffic**, configure **Remote Syslog** on your router or firewall (e.g., OPNsense, pfSense, UniFi) to point to your PC's IP address on **UDP port `5514`**.

---

## ⚙️ Toggling Demo Mode

In `server.py`, set the demo generator flag to `False` if you only want to display real incoming UDP syslog events.

---

## 📄 License

This project is licensed under the **MIT License** – feel free to use it for your own tests, homelab, and customizations.
