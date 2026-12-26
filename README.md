# openHAB-Performance-Testing-Examples

Beispiele zum Buch **openHAB Performance Testing – Vom Testfall zur Hochleistung: Ein Leitfaden für
Systemdiagnose und Tuning** von Michael Christian Dörflinger.

Das Messwerkzeug `ohperf` hat ein eigenes Repository:
[openhab-performance-monitor](https://github.com/Michdo93/openhab-performance-monitor)

## Voraussetzungen

- openHAB 5.2 oder neuer mit den Add-ons *Metrics service*, *Systeminfo Binding* und
  *JavaScript Scripting* (für den Sprachvergleich auch *Python Scripting*)
- Python 3.9 oder neuer auf dem Rechner, von dem aus gemessen wird
- für Prometheus und Grafana ein Rechner mit Ubuntu oder Debian

```bash
git clone https://github.com/Michdo93/openHAB-Performance-Testing-Examples.git
cd openHAB-Performance-Testing-Examples
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

cp kapitel05_vorbereiten/umgebung.sh.example umgebung.sh    # Adresse und Token eintragen
source umgebung.sh
```

> **Achtung:** Lasttests sind absichtliche Überlastung. Führen Sie sie auf einer Testinstanz aus und
> nicht dort, wo Heizung, Türen oder Alarmanlage davon abhängen.

## openHAB einrichten

`openhab-conf` enthält Items, Things, Rules, Rule Templates, Sitemap und Persistence. Die Unterordner
gehören in den Konfigurationsordner von openHAB, bei einer Paketinstallation `/etc/openhab`:

```bash
sudo cp -rn openhab-conf/* /etc/openhab/                     # -n überschreibt nichts Vorhandenes
sudo chown -R openhab:openhab /etc/openhab
```

Gibt es schon eine `persistence/rrd4j.persist`, übernehmen Sie die Zeile für `gPerformance*` von Hand.
Alle Items sind virtuell oder lesen nur Werte des Rechners. Kein Gerät wird geschaltet.

## Inhalt

Die Nummern zählen die Kapitel in der Reihenfolge des Inhaltsverzeichnisses.

| Ordner | Kapitel | Inhalt |
|---|---|---|
| `kapitel04_statistik` | 4 – Statistik, die man wirklich braucht | Mittelwert, Median und Perzentile |
| `kapitel05_vorbereiten` | 5 – openHAB vorbereiten | Add-ons, Metrics-Dienst prüfen, Vorlage für die Zugangsdaten |
| `kapitel06_ohperf` | 6 – ohperf: die erste Messung | Installation und Konfiguration von `ohperf` |
| `kapitel07_stack` | 7 – Docker, Prometheus und Grafana; 11 – Dashboards und Alarme | Docker einrichten; Prometheus, Grafana und `ohperf` als Container; Dashboard; Alarmregeln mit Test |
| `kapitel08_metrics` | 8 – Der Metrics-Dienst | PromQL-Abfragen, die lautesten Items finden |
| `kapitel09_netz` | 9 – Rechner und Netzwerk beobachten; 19 – Engpässe finden | Laufzeit von MQTT-Nachrichten, Einstellung für Mosquitto |
| `kapitel12_rest` | 12 – Die REST API vermessen | Zeiten mit `curl`, Testhaus mit beliebig vielen Items |
| `kapitel15_spike` | 15 – Spike, Burst und Erholung | Spike-Test in Python |
| `kapitel17_dauertest` | 17 – Der Dauertest | Langzeitabfragen für Prometheus |
| `kapitel18_vergleich` | 18 – Vorher und nachher vergleichen | Vergleich nach einem Update |
| `kapitel20_tuning` | 20 – Tuning: JVM, openHAB, Hardware | Speicheroptionen für openHAB |
| `kapitel21_innen` | 21 – ohperf von innen | eigene Tests und eigene Ziele in Python |
| `openhab-conf` | 5, 9, 10, 13 | Konfiguration für openHAB |

### Rule Templates

Nach dem Kopieren erscheinen sie in der Main UI beim Anlegen einer Rule:

| Template | Aufgabe |
|---|---|
| Performance: Stoppuhr zwischen zwei Items | Zeit vom Befehl an ein Item bis zur Änderung eines anderen |
| Performance: Antwortzeit einer Adresse | HTTP-Adresse regelmäßig abrufen, Dauer in ein Item schreiben |
| Performance: Grenzwert mit Kontext | wiederholte Überschreitung melden, zusammen mit einem zweiten Messwert |

## Prometheus und Grafana

```bash
cd kapitel07_stack
sudo ./docker_einrichten.sh         # nur, wenn Docker noch fehlt
./stack_starten.sh                  # legt beim ersten Mal .env an
nano .env                           # Adresse, Token, Passwort eintragen
./stack_starten.sh
```

Danach läuft Grafana auf Port 3000. Datenquelle und Dashboard *openHAB Performance* sind eingerichtet.
`.env` enthält Geheimnisse und steht in `.gitignore`.

## Unterstützen

<a href="https://www.buymeacoffee.com/Michdo93">☕ Buy me a coffee</a>

## Lizenz

MIT, siehe [LICENSE](LICENSE).
