"""Kapitel 9: Laufzeit einer MQTT-Nachricht zum Broker und zurück.

Aufruf: python mqtt_laufzeit.py BROKER [ANZAHL]     (pip install paho-mqtt)
"""
import sys
import threading
import time

import paho.mqtt.client as mqtt

from openhab_performance_monitor import calculate_statistics

broker = sys.argv[1] if len(sys.argv) > 1 else "localhost"
anzahl = int(sys.argv[2]) if len(sys.argv) > 2 else 200
thema = f"ohperf/echo/{time.time_ns()}"
zurueck, bereit = threading.Event(), threading.Event()

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_subscribe = lambda *_: bereit.set()
client.on_message = lambda *_: zurueck.set()
client.connect(broker)
client.loop_start()
client.subscribe(thema)
bereit.wait(5)

for qos in (0, 1, 2):
    dauer, verloren = [], 0
    for nummer in range(anzahl):
        zurueck.clear()
        start = time.perf_counter()
        client.publish(thema, str(nummer), qos=qos)
        if zurueck.wait(2):
            dauer.append((time.perf_counter() - start) * 1000)
        else:
            verloren += 1
        time.sleep(0.02)
    s = calculate_statistics(dauer, verloren)
    print(f"QoS {qos}: p50 {s['p50']:.2f} ms, p95 {s['p95']:.2f} ms, "
          f"max {s['max']:.2f} ms, verloren {verloren}")
client.loop_stop()
