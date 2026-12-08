# Home Assistant Community Apps

[English](../README.md)

Lokale Hardwareüberwachung, Netzwerkdiagnostik und
Infrastruktur-Monitoring für Home Assistant.

## Ein Ökosystem. Acht Stable-Produkte.

**Entdecken. Installieren. Verstehen. Handeln.**

Das Community-Repository verbindet native
Home-Assistant-Integrationen, Supervisor-Apps,
Host-Agenten und Entwicklerwerkzeuge.

Stand: 8. Dezember 2026.

| Produkt | Stable-Version | HACS-Katalog |
| --- | --- | --- |
| Pironman 5 | v1.13.2 | Aufgenommen |
| Powerline2MQTT | v0.2.2 | PR offen |
| Infrastructure NOC | v1.1.0 | PR offen |
| Infrastructure HA Monitor | v1.5.1 | PR offen |
| Windows2MQTT | v0.4.1 | PR offen |
| Bitcoin Pi Node | v0.3.1 | PR offen |
| Bitcoin Node Monitor | v0.2.1 | Einreichung vorbereitet |
| Linux DNAT Bridge | v0.5.0 | Einreichung vorbereitet |

Zusätzlich steht das Python Pironman SDK v0.8.0
als separates Entwicklerwerkzeug zur Verfügung.

Die vier Supervisor-Apps werden unabhängig
von den Upstream-Produkten versioniert.

[Stable-Releases](../README.md#upstream-release-overview) ·
[HACS-Status](../README.md#hacs-distribution-status)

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

## Weitere Integrationen und Werkzeuge

Dieses Repository dient auch als Einstiegspunkt in
das erweiterte Home-Assistant-Ökosystem.

| Projekt | Einsatzbereich |
| --- | --- |
| [Infrastructure NOC](https://github.com/ChristophKomenda/infrastructure-noc) | Zentrale Infrastrukturübersicht |
| [Pironman 5 Integration](https://github.com/ChristophKomenda/pironman5-homeassistant-container) | Raspberry-Pi-Hardwareüberwachung |
| [Windows2MQTT](https://github.com/ChristophKomenda/windows2mqtt) | Windows-Endpunktüberwachung |
| [Powerline2MQTT](https://github.com/ChristophKomenda/powerline2mqtt) | Netzwerkdiagnostik und Companion |
| [Infrastructure HA Monitor](https://github.com/ChristophKomenda/infrastructure-ha-monitor) | Linux-Agenten und Ereigniskorrelation |
| [Bitcoin Pi Node](https://github.com/ChristophKomenda/bitcoin-pi-node) | Local Node Intelligence |
| [Bitcoin Node Monitor](https://github.com/ChristophKomenda/bitcoin-node-monitor) | Remote Node Intelligence |
| [Linux DNAT Bridge](https://github.com/ChristophKomenda/linux-dnat-bridge) | Sichere Konnektivitätsdiagnostik und native Integration |
| [Python Pironman SDK](https://github.com/ChristophKomenda/python-pironman) | Python SDK und API-Konformitätsprüfung |
| [Linux Dual WAN Failover](https://github.com/fidpa/linux-dual-wan-failover) | Unabhängiges Upstream-Projekt zur WAN-Ausfallsicherheit |

### Die richtige Installationsmethode

- **HAOS-Apps:** Direkt aus diesem App-Repository.
- **Native Integrationen:** Entsprechend der Anleitung
  des jeweiligen Projekts über HACS oder manuell.
- **Host-Agenten:** Auf dem zu überwachenden Betriebssystem.
- **Entwicklerwerkzeuge:** Über die jeweilige Python-
  und Entwicklerdokumentation.

Nicht alle verlinkten Projekte sind als HAOS-App verfügbar.
Ihre Versionierung und Validierung erfolgen unabhängig.

## Linux DNAT Bridge v0.5.0

Lokale Überwachung und Diagnose privater
IPv4-Verbindungen mit historischer Konnektivitätsanalyse.

- 156 erfolgreiche Core-Regressionstests.
- 58 erfolgreiche Runtime-Prüfungen auf zwei HA-Versionen.
- Verifiziertes HTTPS und Token-Authentifizierung.
- Dynamische Multi-Host-Überwachung.
- Automatische Wiederherstellung und Reauthentifizierung.
- Fünf verifizierte Release-Artefakte.

Die Integration verändert keine Firewall-Regeln.

Die tatsächliche HACS-Installation und HAOS-Laufzeit
wurden noch nicht separat validiert.

Experimentelle Firewall-Mutationen sind nicht für
produktive Migrationen empfohlen.

[Stable-Release](https://github.com/ChristophKomenda/linux-dnat-bridge/releases/tag/v0.5.0) ·
[Technische Dokumentation](https://github.com/ChristophKomenda/linux-dnat-bridge/blob/main/docs/home-assistant.md)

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
