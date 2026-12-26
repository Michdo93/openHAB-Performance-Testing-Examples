"""Kapitel 15: der Spike-Test als Programm - Antwortzeit, Kontext und Erholung."""
from openhab_performance_monitor import load_settings, run_spike_test

# 5 Sekunden lang 300 Anfragen pro Sekunde
test = run_spike_test(load_settings(), "rest:/rest/items",
                      rate=10, spike=300, seconds=5)

print(f"p95 in der Spitze: {test.statistics('spike')['p95']:.0f} ms")
print(f"CPU dabei:         {test.context['system_cpu']['worst']:.0f} %")
print(f"Erholt nach:       {test.recovery_seconds:.0f} s")
