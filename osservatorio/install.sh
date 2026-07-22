#!/usr/bin/env bash
set -euo pipefail

NGINX_CONF="/etc/nginx/sites-enabled/orientamento-osservatorio.ai4educ.org.conf"
ROOT_DIR="/home/nugh75/orientamento-review/osservatorio"
TUNNEL_NAME="core-tunnel"
HOSTNAME="orientamento-osservatorio.ai4educ.org"

echo "[1/4] Creazione configurazione nginx per $HOSTNAME..."
sudo tee "$NGINX_CONF" > /dev/null <<EOF
server {
    listen 80;
    server_name $HOSTNAME;
    root $ROOT_DIR;
    index index.html;
    charset utf-8;
    location / { try_files \$uri \$uri/ \$uri.html =404; }
    location ~* \\.(css|js|svg|csv|json|pdf)\$ { expires 7d; add_header Cache-Control "public"; }
    error_page 404 /404.html;
}
EOF

echo "[2/4] Test configurazione nginx..."
sudo nginx -t

echo "[3/4] Ricarica nginx..."
sudo systemctl reload nginx

echo "[4/4] Registrazione record DNS su Cloudflare..."
sudo cloudflared tunnel route dns "$TUNNEL_NAME" "$HOSTNAME"

echo ""
echo "OK — https://$HOSTNAME"
