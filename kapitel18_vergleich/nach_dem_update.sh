#!/usr/bin/env bash
# Kapitel 18: Ist openHAB nach einem Update langsamer geworden?
# Beim ersten Aufruf entsteht die Baseline, danach wird verglichen.
set -euo pipefail

ordner="${1:-messungen}"
mkdir -p "$ordner"
messen() {
    ohperf load rest:/rest/items --rate 10 --seconds 60 >/dev/null   # aufwärmen
    ohperf load rest:/rest/items --rate 10 --seconds 120 -o "$1"
}

if [[ ! -f "$ordner/baseline.json" ]]; then
    messen "$ordner/baseline.json"
    echo "Baseline gespeichert. Nach dem Update noch einmal aufrufen."
    exit 0
fi
neu="$ordner/$(date +%Y-%m-%d_%H%M).json"
messen "$neu" || echo "Achtung: Grenzwerte verletzt oder Test abgebrochen"
ohperf compare "$ordner/baseline.json" "$neu"
