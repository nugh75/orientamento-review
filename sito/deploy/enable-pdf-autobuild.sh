#!/usr/bin/env bash
# Rigenera automaticamente DOCX e PDF ogni volta che il rapporto HTML cambia.
#
#   sudo ./deploy/enable-pdf-autobuild.sh
#
# Installa due unità systemd: un path unit che sorveglia report.html tramite
# inotify e un service oneshot che lancia scripts/build-downloads.sh.
# Disinstallazione: sudo ./deploy/enable-pdf-autobuild.sh --disable
set -euo pipefail

if [[ $EUID -ne 0 ]]; then
  echo "Serve sudo: sudo $0" >&2
  exit 1
fi

PROGETTO=$(cd "$(dirname "$0")/.." && pwd)
UTENTE=$(stat -c %U "$PROGETTO")
GRUPPO=$(stat -c %G "$PROGETTO")
CASA=$(getent passwd "$UTENTE" | cut -d: -f6)
SORGENTE="$PROGETTO/public/data/report.html"
SCRIPT="$PROGETTO/scripts/build-downloads.sh"
NOME=orientamento-report-pdf

if [[ ${1:-} == --disable ]]; then
  systemctl disable --now "$NOME.path" 2>/dev/null || true
  rm -f "/etc/systemd/system/$NOME.path" "/etc/systemd/system/$NOME.service"
  systemctl daemon-reload
  echo "Rigenerazione automatica disattivata."
  exit 0
fi

[[ -x $SCRIPT ]] || { echo "script di build non eseguibile: $SCRIPT" >&2; exit 1; }
[[ -f $SORGENTE ]] || { echo "rapporto non trovato: $SORGENTE" >&2; exit 1; }
for cmd in pandoc soffice; do
  command -v "$cmd" >/dev/null || { echo "manca $cmd sull'host" >&2; exit 1; }
done

cat > "/etc/systemd/system/$NOME.service" <<UNIT
[Unit]
Description=Rigenera DOCX e PDF del rapporto sull'orientamento
After=network.target

[Service]
Type=oneshot
User=$UTENTE
Group=$GRUPPO
Environment=HOME=$CASA
WorkingDirectory=$PROGETTO
# Attesa breve: accorpa i salvataggi ravvicinati dell'editor in una sola build.
ExecStartPre=/bin/sleep 10
ExecStart=$SCRIPT
Nice=10
TimeoutStartSec=600
UNIT

cat > "/etc/systemd/system/$NOME.path" <<UNIT
[Unit]
Description=Sorveglia il rapporto HTML e rigenera i download

[Path]
PathChanged=$SORGENTE
Unit=$NOME.service

[Install]
WantedBy=multi-user.target
UNIT

systemctl daemon-reload
systemctl enable --now "$NOME.path"

echo "Attivata. Stato:"
systemctl status "$NOME.path" --no-pager | head -5
echo
echo "Log delle rigenerazioni:  journalctl -u $NOME.service -f"
echo "Disattivazione:           sudo $0 --disable"
