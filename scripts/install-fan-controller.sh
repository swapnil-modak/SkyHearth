#!/bin/bash
# Install SkyHearth Smart Noctua Fan Controller systemd service on Orange Pi Zero 3W
set -e

if [ "$(id -u)" -ne 0 ]; then
  echo "Please run as root (e.g. sudo ./scripts/install-fan-controller.sh)"
  exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
install -m 755 "$SCRIPT_DIR/skyhearth-fan.py" /usr/local/bin/skyhearth-fan.py

cat > /etc/systemd/system/skyhearth-fan.service << 'EOF'
[Unit]
Description=SkyHearth Smart Noctua Fan Controller
After=multi-user.target

[Service]
Type=simple
ExecStart=/usr/local/bin/skyhearth-fan.py
Restart=always
RestartSec=3

[Install]
WantedBy=multi-user.target
EOF

systemctl daemon-reload
systemctl enable --now skyhearth-fan.service
systemctl status skyhearth-fan.service --no-pager
