#!/usr/bin/env bash
# Protegge il salvataggio del rapporto con ai4auth (forward-auth), lasciando
# pubblica la lettura del sito.
#
#   sudo ./deploy/enable-report-auth.sh
#
# Cosa fa: riscrive il vhost orientamento-sw.ai4educ.org aggiungendo
#   - /internal/ai4auth/verify  → 127.0.0.1:9091/api/verify
#   - /api/report               → 127.0.0.1:8131, dietro auth_request
# La location / resta invariata. Il file precedente viene salvato con timestamp
# e ripristinato automaticamente se `nginx -t` fallisce.
set -euo pipefail

VHOST=/etc/nginx/sites-available/orientamento-sw.ai4educ.org.conf
ENABLED=/etc/nginx/sites-enabled/orientamento-sw.ai4educ.org.conf
BACKUP="${VHOST}.bak.$(date +%Y-%m-%d-%H%M%S)"

if [[ $EUID -ne 0 ]]; then
  echo "Serve sudo: sudo $0" >&2
  exit 1
fi

if [[ ! -f $VHOST ]]; then
  echo "Vhost non trovato: $VHOST" >&2
  exit 1
fi

MARKER="# generato-da: enable-report-auth.sh"

# Rilanciabile: se il blocco è stato scritto da questo script lo si riscrive,
# se invece è comparso un ai4auth di altra provenienza non si tocca nulla.
if grep -q "ai4auth" "$VHOST" && ! grep -qF "$MARKER" "$VHOST" &&
  ! grep -q "Unico percorso protetto" "$VHOST"; then
  echo "Il vhost contiene un blocco ai4auth che non ho scritto io. Controllalo a mano:" >&2
  echo "  $VHOST" >&2
  exit 1
fi

cp -a "$VHOST" "$BACKUP"
echo "Backup: $BACKUP"

echo "$MARKER" > "$VHOST"

# Heredoc quotato: le variabili qui sotto sono di nginx, bash non deve toccarle.
cat >> "$VHOST" <<'NGINX'
server {
    listen 80;
    server_name orientamento-sw.ai4educ.org;

    # Verifica della sessione ai4educ (ai4auth). Usata solo dalle location
    # che dichiarano auth_request: non è raggiungibile dall'esterno.
    location = /internal/ai4auth/verify {
        internal;
        proxy_pass http://127.0.0.1:9091/api/verify;
        proxy_pass_request_body off;
        proxy_set_header Content-Length "";
        proxy_set_header Host $host;
        proxy_set_header X-Original-URL https://$http_host$request_uri;
        proxy_set_header X-Forwarded-Proto https;
        proxy_set_header Cookie $http_cookie;
    }

    # Unico percorso protetto: /api/report per la scrittura e
    # /api/report/whoami per sapere se mostrare il pulsante di modifica.
    # La lettura del sito resta pubblica. Niente error_page 401: il 401 deve
    # tornare al JavaScript, che nasconde il pulsante invece di redirigere.
    location /api/report {
        auth_request /internal/ai4auth/verify;
        auth_request_set $a4_user $upstream_http_remote_user;
        auth_request_set $a4_email $upstream_http_remote_email;
        auth_request_set $a4_name $upstream_http_remote_name;
        auth_request_set $a4_groups $upstream_http_remote_groups;
        proxy_set_header Remote-User $a4_user;
        proxy_set_header Remote-Email $a4_email;
        proxy_set_header Remote-Name $a4_name;
        proxy_set_header Remote-Groups $a4_groups;

        proxy_pass http://127.0.0.1:8131;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto https;
        proxy_http_version 1.1;
        client_max_body_size 8m;
    }

    location / {
        proxy_pass http://localhost:8130;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto https;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_buffer_size 128k;
        proxy_buffers 4 256k;
        proxy_busy_buffers_size 256k;
    }
}
NGINX

if [[ ! -e $ENABLED ]]; then
  ln -s "$VHOST" "$ENABLED"
  echo "Vhost abilitato: $ENABLED"
fi

if ! nginx -t; then
  echo "nginx -t fallito: ripristino il file precedente." >&2
  cp -a "$BACKUP" "$VHOST"
  exit 1
fi

systemctl reload nginx
echo "Fatto. Salvataggio del rapporto protetto da ai4auth."
