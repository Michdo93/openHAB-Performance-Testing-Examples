"""Kapitel 21: Wie wächst die Laufzeit einer Rule mit ihrer Arbeit?"""
from openhab_performance_monitor import load_settings, measure_rule_execution

einstellungen = load_settings()
print("Durchgänge        DSL   JavaScript     Python   (Median in ms)")
for arbeit in (10, 100, 500, 1000):
    zeile = []
    for sprache in ("dsl", "js", "py"):
        ergebnis = measure_rule_execution(einstellungen, sprache, arbeit,
                                          count=40, rate=4)
        zeile.append(ergebnis.statistics(key="execution")["p50"])
    print(f"{arbeit:>10} {zeile[0]:>10.2f} {zeile[1]:>12.2f} {zeile[2]:>10.2f}")
