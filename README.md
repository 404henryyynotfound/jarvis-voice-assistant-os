# J.A.R.V.I.S. — Desk Companion & Voice HUD

A local, self-hosted voice assistant and desk HUD built for Raspberry Pi hardware. Say **"JARVIS"** or **"Hey Jarvis"** to ask questions, check your daily schedule, and control media in a focused full-screen interface.

🌐 **Project Site:** [jarvis-asst.surge.sh](http://surge.sh)

---

## Core Capabilities

* **Hands-Free Voice AI:** Wake-word activation powered locally via Ollama without relying on cloud AI subscriptions.
* **Audio & Podcasts:** Built-in desk playback controls for Apple Podcasts and music streaming.
* **Connected Dashboard:** Glanceable widget view displaying iCloud calendar events and local weather.
* **Locked-Down Kiosk:** Runs as a dedicated, full-screen appliance on boot with no distracting desktop clutter.

---

## Hardware Requirements

* **Compute:** Raspberry Pi 5 (4 GB RAM minimum) or dual-Pi setup (Pi 5 host + Pi 3A+ display client)
* **Operating System:** Raspberry Pi OS Lite (64-bit)
* **Storage:** microSD card or SSD
* **Display:** Touchscreen recommended
* **Network:** Wi-Fi or Ethernet connection

---

## Quick Start Installation

1. **Flash the OS:** Install **Raspberry Pi OS Lite (64-bit)** onto your SD card using the Raspberry Pi Imager with SSH and Wi-Fi enabled.
2. **Clone this repository:**
   ```bash
   git clone https://github.com/404henryyynotfound/jarvis-voice-assistant-os.git
   cd jarvis-voice-assistant-os
   ```
3. **Run the installer:**
   ```bash
   chmod +x install.sh
   ./install.sh
   ```
4. **Configure your AI host:** Point the assistant config to your local Ollama server IP (e.g., `http://<PI5_IP>:11434`) and reboot to launch the kiosk automatically.

---

## Status & Roadmap

* **Current Release:** `JARVIS One` (In active development)
* **Deployment Model:** 100% Self-Hosted

---

## Author & License

Designed and built by **Henry**.  
Licensed under the **Apache License 2.0** — see the `LICENSE` file for details.
