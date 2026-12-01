# Home Assistant Community Apps

[English](../README.md)

Lokale Hardwareüberwachung, Netzwerkdiagnostik und
Infrastruktur-Monitoring für Home Assistant.

## Verfügbare Apps

| App | Anwendungsbereich |
| --- | --- |
| [Powerline2MQTT](../powerline2mqtt) | Powerline- und HomePlug-Netzwerkdiagnostik |
| [Infrastructure HA Monitor](../infrastructure-ha-monitor) | Übergreifende Infrastrukturdiagnostik |
| [Pironman IR Receiver](../pironman-ir-receiver) | Lokaler Infrarotempfang |
| [Bitcoin Node Monitor](../bitcoin-node-monitor) | Bitcoin-Core-Monitoring |

Aktuelle Versionen, Architekturen und Teststände findest du
im [App-Katalog](../README.md#available-apps) und in der
[Kompatibilitätsübersicht](../README.md#compatibility-and-readiness).

## Installation

1. [Repository zu Home Assistant hinzufügen](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2FChristophKomenda%2Fhome-assistant-apps).
2. Gewünschte App auswählen.
3. Voraussetzungen und Dokumentation lesen.
4. App installieren und konfigurieren.
5. App starten und Protokolle kontrollieren.
6. MQTT-Geräte oder erwartete Ereignisse überprüfen.

Der App Store setzt eine Supervisor-basierte Installation
wie Home Assistant OS voraus. Bei Home Assistant Container
gelten die Installationsanleitungen der einzelnen Projekte.

## Kompatibilität

Nicht alle Apps wurden bereits direkt aus diesem zentralen
Repository unter Home Assistant OS getestet.

Powerline2MQTT unterstützt kompatible HomePlug-Geräte,
jedoch keine G.hn-Adapter.

Der Pironman IR Receiver benötigt kompatible Hardware
und Zugriff auf das LIRC-Gerät.

Bitcoin RPC darf nicht direkt im Internet freigegeben werden.

## Hilfe und Feedback

- [Fehler melden](https://github.com/ChristophKomenda/home-assistant-apps/issues/new?template=distribution.yml)
- [Kompatibilität melden](https://github.com/ChristophKomenda/home-assistant-apps/issues/new?template=compatibility.yml)
- [Troubleshooting](troubleshooting.md)
- [Entwicklung unterstützen](https://github.com/sponsors/ChristophKomenda)

Bei einem Repository-Wechsel zuerst die Konfiguration sichern
und die alte App stoppen. Keine doppelten MQTT-Collector mit
identischer Node-ID betreiben.

Dieses Repository ist ein unabhängiges Community-Projekt.
