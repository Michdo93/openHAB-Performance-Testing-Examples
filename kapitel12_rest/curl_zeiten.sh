#!/usr/bin/env bash
# Kapitel 12: zerlegt eine Anfrage in ihre Abschnitte (Sekunden ab dem Start)
adresse="${1:-${OPENHAB_URL:-http://localhost:8080}/rest/items}"
curl -s -o /dev/null -w 'HTTP:   %{http_code}
DNS:    %{time_namelookup} s
TCP:    %{time_connect} s
TLS:    %{time_appconnect} s
TTFB:   %{time_starttransfer} s
Gesamt: %{time_total} s
Größe:  %{size_download} Bytes
' "$adresse"
