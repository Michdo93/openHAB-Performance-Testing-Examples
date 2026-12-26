#!/usr/bin/env bash
# Kapitel 7: prüft die Voraussetzungen und startet Prometheus, Grafana und ohperf.
set -euo pipefail
cd "$(dirname "$0")"

if [[ ! -f .env ]]; then
    cp .env.example .env
    chmod 600 .env
    echo "Ich habe .env angelegt. Bitte ausfüllen und das Skript noch einmal starten."
    exit 1
fi
if grep -Eq '^[A-Z_]+=.*HIER_|^OPENHAB_IP=192\.0\.2\.' .env; then
    echo "In .env stehen noch Platzhalter." >&2
    exit 1
fi
. ./.env

metriken="http://$OPENHAB_IP:8080/rest/metrics/prometheus"
if ! curl -fsS -m 10 -o /dev/null "$metriken"; then
    echo "Der Metrics-Dienst von openHAB antwortet nicht unter $OPENHAB_IP." >&2
    echo "Ist das Add-on 'Metrics service' installiert?" >&2
    exit 1
fi
docker compose up -d --build
docker compose ps
echo "Grafana: http://$(hostname):3000 (Benutzer admin)"
