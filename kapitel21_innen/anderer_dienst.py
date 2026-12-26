"""Kapitel 21: ein eigenes Ziel - Lasttest für einen beliebigen Webdienst.

Aufruf: python anderer_dienst.py http://localhost:8080/basicui/app
"""
import sys
import urllib.request

from openhab_performance_monitor import (Stage, load_settings, run_test, targets,
                                         text_report)


class WebTarget:
    def __init__(self, adresse, timeout):
        self.adresse, self.timeout = adresse, timeout

    def __enter__(self):
        return self

    def __exit__(self, *fehler):
        pass

    def call(self, nummer):
        try:
            with urllib.request.urlopen(self.adresse, timeout=self.timeout) as antwort:
                return {"size": len(antwort.read())}
        except OSError as fehler:
            raise targets.TargetError(str(fehler)) from fehler


einstellungen = load_settings()
ziel = WebTarget(sys.argv[1], einstellungen.timeout)
print(text_report(run_test(einstellungen, ziel, [Stage("web", 20, 10)], "web")))
