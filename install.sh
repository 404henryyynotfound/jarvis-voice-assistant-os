#!/bin/bash
set -e

echo "=========================================="
echo "   J.A.R.V.I.S. OS — Kiosk Installer"
echo "=========================================="

# Prevent running the whole script as root so $USER resolves to the actual user
if [ "$EUID" -eq 0 ]; then
  echo "❌ Please run this script as your normal user (e.g., ./install.sh), NOT with sudo."
  exit 1
fi

APP_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CURRENT_USER="$USER"

echo "1. Updating system and installing dependencies..."
sudo apt update
sudo apt install -y \
  cage \
  python3-pygame \
  python3-requests \
  python3-pip \
  python3-pyaudio \
  alsa-utils \
  git

# Install additional Python packages if requirements.txt exists
if [ -f "$APP_DIR/requirements.txt" ]; then
  echo "2. Installing Python libraries from requirements.txt..."
  pip3 install --break-system-packages -r "$APP_DIR/requirements.txt"
fi

echo "3. Enabling console auto-login for kiosk boot..."
if command -v raspi-config &> /dev/null; then
  # B2 = Console Autologin on Raspberry Pi OS
  sudo raspi-config nonint do_boot_behaviour B2
fi

echo "4. Creating J.A.R.V.I.S. Kiosk systemd service..."
SERVICE_FILE="/etc/systemd/system/jarvis-kiosk.service"

sudo bash -c "cat > $SERVICE_FILE" <<EOF
[Unit]
Description=J.A.R.V.I.S. Desk HUD Kiosk
After=network-online.target sound.target
Wants=network-online.target

[Service]
User=$CURRENT_USER
WorkingDirectory=$APP_DIR
Environment=XDG_RUNTIME_DIR=/run/user/$(id -u $CURRENT_USER)
Environment=WLR_LIBINPUT_NO_DEVICES=1
ExecStart=/usr/bin/cage -s -- /usr/bin/python3 $APP_DIR/main.py
Restart=always
RestartSec=3

[Install]
WantedBy=multi-user.target
EOF

echo "5. Enabling J.A.R.V.I.S. to start on boot..."
sudo systemctl daemon-reload
sudo systemctl enable jarvis-kiosk.service

echo "=========================================="
echo "✅ Installation complete!"
echo "Reboot your Raspberry Pi to launch J.A.R.V.I.S.:"
echo "   sudo reboot"
echo "=========================================="
