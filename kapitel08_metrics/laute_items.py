"""Kapitel 8: Welche Items erzeugen die meisten Events?

Aufruf: python laute_items.py SEKUNDEN
"""
import os
import sys
import time
import urllib.request

from openhab_performance_monitor import parse_metrics

openhab = os.environ.get("OPENHAB_URL", "http://localhost:8080")
sekunden = int(sys.argv[1]) if len(sys.argv) > 1 else 60


def zaehler():
    """Item -> Anzahl seiner Events seit dem Start von openHAB."""
    summe = {}
    with urllib.request.urlopen(openhab + "/rest/metrics/prometheus") as antwort:
        for name, labels, wert in parse_metrics(antwort.read().decode()):
            teile = labels.get("topic", "").split("/")
            if name == "event_count_total" and teile[1:2] == ["items"]:
                summe[teile[2]] = summe.get(teile[2], 0) + wert
    return summe


vorher = zaehler()
time.sleep(sekunden)
zuwachs = {item: wert - vorher.get(item, 0) for item, wert in zaehler().items()}
for item, anzahl in sorted(zuwachs.items(), key=lambda paar: -paar[1])[:10]:
    if anzahl:
        print(f"{anzahl / sekunden:8.2f}/s  {item}")
