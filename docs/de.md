# Home Assistant Community Apps

[English](../README.md)

Lokale Hardwareüberwachung, Netzwerkdiagnostik und
Infrastruktur-Monitoring für Home Assistant.

## Ein Ökosystem. Neun Stable-Produkte.

**Entdecken. Installieren. Verstehen. Handeln.**

Das Community-Repository verbindet native
Home-Assistant-Integrationen, Supervisor-Apps,
Host-Agenten und Entwicklerwerkzeuge.

Stand: 29. Dezember 2026.

| Produkt | Stable-Version | HACS-Katalog |
| --- | --- | --- |
| Pironman 5 | v1.14.0 | Aufgenommen |
| Powerline2MQTT | v0.2.2 | Aufgenommen |
| Infrastructure NOC | v1.1.2 | Aufgenommen |
| Infrastructure HA Monitor | v1.5.3 | Aufgenommen |
| Windows2MQTT | v0.4.2 | Aufgenommen |
| Bitcoin Pi Node | v0.3.2 | Aufgenommen |
| Bitcoin Node Monitor | v0.2.2 | Aufgenommen |
| Linux DNAT Bridge | v0.5.2 | Aufgenommen |
| Linux Firewall Monitor | v0.2.1 | Aufgenommen |

Zusätzlich steht das Python Pironman SDK v1.0.1
als separates Entwicklerwerkzeug zur Verfügung. Die Alpha-Versionen
v1.1.0-alpha.1 (SDK) und v1.15.0-alpha.1 (Pironman-Integration)
sind Entwicklungsvorschauen; die echte Ultra-Hardwarevalidierung steht aus.

**Alle neun eingereichten Integrationen sind im HACS-Standardkatalog enthalten.**
Es sind keine HACS-Einreichungen mehr offen.

**Meilenstein am 28.–29. Dezember:** Infrastructure NOC,
Infrastructure HA Monitor, Linux DNAT Bridge, Linux Firewall Monitor
und Bitcoin Node Monitor wurden in den HACS-Standardkatalog aufgenommen.
Das ist keine Aussage über eine HAOS-App-Verfügbarkeit oder neue Laufzeittests.

Die vier Supervisor-Apps werden unabhängig
von den Upstream-Produkten versioniert. Das experimentelle
Bitcoin-Node-Monitor-App-Paket bleibt bei 0.2.0-beta.1,
obwohl die Upstream-Integration v0.2.2 stabil veröffentlicht ist.
Die HACS-Integration wird separat installiert und benötigt die laufende App.
[HACS-Schnellstart und Migration](https://github.com/ChristophKomenda/bitcoin-node-monitor#install-the-home-assistant-integration-hacs).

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
| [Linux Firewall Monitor](https://github.com/ChristophKomenda/linux-firewall-monitor) | Linux-Firewall- und SSH-Sicherheitsstatus, Konfigurationsänderungen |
| [Python Pironman SDK](https://github.com/ChristophKomenda/python-pironman) | Python SDK und API-Konformitätsprüfung |
| [Linux Dual WAN Failover](https://github.com/fidpa/linux-dual-wan-failover) | Unabhängiges Upstream-Projekt zur WAN-Ausfallsicherheit |

### Die richtige Installationsmethode

- **HAOS-Apps:** Direkt aus diesem App-Repository.
- **Native Integrationen:** In HACS nach dem jeweiligen Projekt suchen
  und der Upstream-Installationsanleitung folgen.
- **Host-Agenten:** Auf dem zu überwachenden Betriebssystem.
- **Entwicklerwerkzeuge:** Über die jeweilige Python-
  und Entwicklerdokumentation.

Nicht alle verlinkten Projekte sind als HAOS-App verfügbar.
Ihre Versionierung und Validierung erfolgen unabhängig.

## Aktuelle Maintenance-Releases

- **Infrastructure NOC v1.1.2:** Gespeicherte Discovery-Filter lassen sich leeren; 40 Regressionstests und 6/6 CI-Jobs erfolgreich. Minimaler Backport auf v1.1.1; keine neuen Laufzeittests. [Release](https://github.com/ChristophKomenda/infrastructure-noc/releases/tag/v1.1.2).
- **Infrastructure HA Monitor v1.5.3:** MQTT-Discovery meldet die tatsächlich installierte Agent-Version; 462 lokale Unit-Tests erfolgreich. Das experimentelle Supervisor-Paket bleibt bei 0.1.0-alpha.2. Keine neue Laufzeitvalidierung. [Release](https://github.com/ChristophKomenda/infrastructure-ha-monitor/releases/tag/v1.5.3).

## Linux DNAT Bridge v0.5.2

Lokale Überwachung und Diagnose privater
IPv4-Verbindungen mit historischer Konnektivitätsanalyse.

- v0.5.2: 156 Core-Regressionstests, 20 HA-Client- und 18 Frontend-Tests erfolgreich.
- v0.5.0: 58 erfolgreiche Runtime-Prüfungen auf zwei HA-Versionen.
- Verifiziertes HTTPS und Token-Authentifizierung.
- Dynamische Multi-Host-Überwachung.
- Automatische Wiederherstellung und Reauthentifizierung.
- v0.5.2: 9/9 CI-Jobs erfolgreich; Wheel, Quellarchiv und SHA256-Prüfsummen veröffentlicht.

v0.5.2 nutzt den nativen Home-Assistant-Options-Reload
und entfernt den redundanten Update-Listener, um doppelte
Reloads bei Reauthentifizierung und Rekonfiguration zu vermeiden.
Es werden keine neuen Laufzeit- oder Hardwaretests behauptet.
Die Home-Assistant-Integration verändert keine Firewall-Regeln.

Die tatsächliche HACS-Installation und HAOS-Laufzeit
wurden noch nicht separat validiert.

Experimentelle Firewall-Mutationen sind nicht für
produktive Migrationen empfohlen.

[Stable-Release](https://github.com/ChristophKomenda/linux-dnat-bridge/releases/tag/v0.5.2) ·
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
