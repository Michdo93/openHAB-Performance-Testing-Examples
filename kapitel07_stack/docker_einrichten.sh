#!/usr/bin/env bash
# Kapitel 7: richtet Docker aus dem offiziellen Repository ein (Ubuntu und Debian).
# Aufruf: sudo ./docker_einrichten.sh [benutzer]
set -euo pipefail

if [[ $EUID -ne 0 ]]; then
    echo "Bitte mit sudo aufrufen." >&2
    exit 1
fi
. /etc/os-release
case "$ID" in
    ubuntu|debian) ;;
    *) echo "Nur für Ubuntu und Debian, gefunden: $ID" >&2; exit 1 ;;
esac

if docker compose version >/dev/null 2>&1; then
    echo "Docker mit Compose ist schon da: $(docker --version)"
else
    apt-get update
    apt-get install -y ca-certificates curl
    install -m 0755 -d /etc/apt/keyrings
    quelle="https://download.docker.com/linux/$ID"
    schluessel=/etc/apt/keyrings/docker.asc
    curl -fsSL "$quelle/gpg" -o "$schluessel"
    chmod a+r "$schluessel"
    echo "deb [arch=$(dpkg --print-architecture) signed-by=$schluessel]" \
         "$quelle $VERSION_CODENAME stable" \
         > /etc/apt/sources.list.d/docker.list
    apt-get update
    apt-get install -y docker-ce docker-ce-cli containerd.io \
         docker-buildx-plugin docker-compose-plugin
fi
systemctl enable --now docker

benutzer="${1:-${SUDO_USER:-}}"
if [[ -n "$benutzer" && "$benutzer" != root ]]; then
    usermod -aG docker "$benutzer"
    echo "$benutzer darf Docker nach der nächsten Anmeldung ohne sudo benutzen."
fi
