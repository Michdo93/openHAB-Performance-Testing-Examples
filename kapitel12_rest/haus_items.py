"""Kapitel 12: erzeugt eine Items-Datei mit vielen virtuellen Items.

Aufruf: python haus_items.py 500 > /etc/openhab/items/perf_haus.items
"""
import sys

anzahl = int(sys.argv[1]) if len(sys.argv) > 1 else 500
arten = [("Switch", "Licht"), ("Number:Temperature", "Temperatur"),
         ("Dimmer", "Helligkeit"), ("Contact", "Fenster"), ("Rollershutter", "Rollladen")]

print('Group gPerfHaus "Testhaus"')
for nummer in range(anzahl):
    art, name = arten[nummer % len(arten)]
    raum = nummer // len(arten) + 1
    print(f'{art} Perf_Raum{raum:03}_{name} "Raum {raum} {name}" (gPerfHaus) '
          f'["Performance"] {{ autoupdate="true" }}')
