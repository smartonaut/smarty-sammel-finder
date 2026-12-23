#!/bin/bash
set -e
install -d -m 755 /opt/pinky-ext
install -m 644 /tmp/pinky-klon-install/ext.crx /opt/pinky-ext/pinky-klon.crx
install -m 644 /tmp/pinky-klon-install/update.xml /opt/pinky-ext/update.xml
cat > /etc/systemd/system/pinky-ext-server.service <<'EOF'
[Unit]
Description=Lokaler CRX-Server fuer Pinky-Klon (Brave Policy Force-Install)
After=network.target

[Service]
ExecStart=/usr/bin/python3 -m http.server 8790 --bind 127.0.0.1 --directory /opt/pinky-ext
Restart=always
User=nobody
Group=nogroup

[Install]
WantedBy=multi-user.target
EOF
systemctl daemon-reload
systemctl enable --now pinky-ext-server.service
mkdir -p /etc/brave/policies/managed
install -m 644 /tmp/pinky-klon-install/pinky_klon.json /etc/brave/policies/managed/pinky_klon.json
sleep 1
systemctl is-active pinky-ext-server.service
curl -s -o /dev/null -w "update.xml %{http_code}\n" http://127.0.0.1:8790/update.xml
curl -s -o /dev/null -w "crx %{http_code}\n" http://127.0.0.1:8790/pinky-klon.crx
ls -la /etc/brave/policies/managed/
