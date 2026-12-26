"""Kapitel 4: warum der Mittelwert bei Antwortzeiten in die Irre führt."""
from openhab_performance_monitor import calculate_statistics

zeiten = [35] * 95 + [1000] * 5            # Millisekunden, ausgedacht
s = calculate_statistics(zeiten)
print(f"Mittelwert {s['mean']:.0f} ms, Median {s['p50']:.0f} ms, "
      f"p99 {s['p99']:.0f} ms")
print(f"Standardabweichung {s['stdev']:.0f} ms")
