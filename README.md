<div align="center">

# Home Assistant Community Apps

**Connect. Monitor. Automate.**

Discover local-first Home Assistant apps, native integrations,
host agents and developer tools for hardware intelligence,
network diagnostics, security observability and reliable self-hosted infrastructure.

**One ecosystem. Independent products. Local control.**

**Home Assistant OS apps:** Add the Supervisor app repository.

[![Add repository to Home Assistant](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2FChristophKomenda%2Fhome-assistant-apps)

**Native integrations:** [Browse nine HACS integrations and installation links](#hacs-distribution-status). They are installed separately; adding the Supervisor repository does not install them.

<img src="assets/community-logo.svg" width="280" alt="Community Apps — Local-first home automation">

[![Validation](https://github.com/ChristophKomenda/home-assistant-apps/actions/workflows/validate.yml/badge.svg)](https://github.com/ChristophKomenda/home-assistant-apps/actions/workflows/validate.yml)
[![Build checks](https://github.com/ChristophKomenda/home-assistant-apps/actions/workflows/build-apps.yml/badge.svg)](https://github.com/ChristophKomenda/home-assistant-apps/actions/workflows/build-apps.yml)
[![Release sync](https://github.com/ChristophKomenda/home-assistant-apps/actions/workflows/sync-upstream.yml/badge.svg)](https://github.com/ChristophKomenda/home-assistant-apps/actions/workflows/sync-upstream.yml)

[Apps](#available-apps) ·
[Integrations](#native-integrations-and-companions) ·
[Releases](#upstream-release-overview) ·
[HACS](#hacs-distribution-status) ·
[Developer tools](#developer-tools) ·
[Quick start](#quick-start) ·
[Compatibility](#compatibility-and-readiness) ·
[Support](#support) ·
[Deutsch](docs/de.md)

</div>

## Monitor what matters

**Stay aware. Stay prepared. Stay in control.**

Discover the right tool for your hardware, infrastructure
and Home Assistant environment.

Whether you operate a single Raspberry Pi, monitor multiple
Linux hosts or diagnose a complex local network, start with
the problem you want to solve.

Bring local hardware, network connectivity and infrastructure
diagnostics into your existing Home Assistant environment.

- **Local-first:** Designed around local services and hardware.
- **Centralized:** Discover multiple apps through one repository.
- **Transparent:** Traceable upstream releases and validation.
- **Open source:** Inspect, contribute to and improve the software.
- **Community-driven:** Help validate new hardware and configurations.

## One ecosystem. Independent products.

**Discover. Install. Understand. Act.**

Choose the right solution for your environment,
understand its requirements and follow a clear
installation journey.

| Ecosystem component | Availability |
| --- | --- |
| Stable upstream products | 9 |
| Stable Python SDK | 1 |
| Direct Supervisor app packages | 4 |
| HACS default catalog inclusions | 9 |
| Open HACS submissions | 0 |

Distribution snapshot: December 29, 2026.

The ecosystem connects independent projects without
forcing them into a single deployment architecture.

### Designed around your goals

| Your need | Ecosystem response |
| --- | --- |
| Understand hardware health | Native hardware monitoring |
| Recognize network instability | Connectivity intelligence |
| Investigate infrastructure incidents | Cross-host diagnostics |
| Monitor operating systems | Independent host agents |
| Assess Linux security posture | Firewall and SSH security observability |
| Understand Bitcoin node health | Local and remote Node Intelligence |
| Build reliable integrations | Python SDK and API conformance |
| Update with confidence | Published validation and release evidence |
| Choose the right installation | Environment-specific documentation |

### Product lifecycle

    Discover
        |
        +-- Understand requirements
        |
        +-- Choose installation method
        |
        +-- Install and configure
        |
        +-- Verify expected behavior
        |
        +-- Monitor and improve

Stable upstream software does not imply stable
Supervisor packaging or universal runtime compatibility.

Each project documents its own validation boundaries.

## Find the right solution

| Your goal | Start here |
| --- | --- |
| Understand your infrastructure | [Infrastructure NOC](https://github.com/ChristophKomenda/infrastructure-noc) |
| Monitor Raspberry Pi hardware | [Pironman 5 Integration](https://github.com/ChristophKomenda/pironman5-homeassistant-container) |
| Understand your Powerline network | [Powerline2MQTT](powerline2mqtt) |
| Monitor a Windows computer | [Windows2MQTT](https://github.com/ChristophKomenda/windows2mqtt) |
| Monitor a remote Bitcoin node | [Bitcoin Node Monitor](bitcoin-node-monitor) |
| Operate a local Bitcoin node | [Bitcoin Pi Node](https://github.com/ChristophKomenda/bitcoin-pi-node) |
| Diagnose Linux forwarding and network boundaries | [Linux DNAT Bridge](https://github.com/ChristophKomenda/linux-dnat-bridge) |
| Monitor Linux firewall security and configuration drift | [Linux Firewall Monitor](https://github.com/ChristophKomenda/linux-firewall-monitor) |
| Develop or validate hardware integrations | [Python Pironman SDK](https://github.com/ChristophKomenda/python-pironman) |

This repository is the entry point to an independent
community ecosystem. Choose the installation method
that matches your environment.

## Choose your installation path

| Your environment | Recommended starting point |
| --- | --- |
| Home Assistant OS | Add this repository to the Supervisor app store |
| Home Assistant Container | Follow upstream native integration or standalone installation instructions |
| HACS | Check the individual integration's installation guide |
| Linux server | Install the appropriate host agent or diagnostic tool |
| Windows computer | Install Windows2MQTT on the monitored endpoint |
| Python development | Use the Python Pironman SDK and conformance toolkit |

Not every project is a Supervisor app. Native integrations,
host agents and Python packages have independent installation
requirements and release channels.

## Available apps

These four applications are distributed directly through
this Home Assistant Supervisor repository.

<!-- app-catalog:begin -->

| App | Version | Architecture |
| --- | --- | --- |
| <img src="assets/powerline2mqtt.svg" width="36" alt=""> **[Powerline2MQTT](powerline2mqtt)** | `0.4.0-rc.1` | aarch64, amd64 |
| <img src="assets/infrastructure-ha-monitor.svg" width="36" alt=""> **[Infrastructure HA Monitor](infrastructure-ha-monitor)** | `0.1.0-alpha.2` | aarch64, amd64 |
| <img src="assets/pironman-ir-receiver.svg" width="36" alt=""> **[Pironman IR Receiver](pironman-ir-receiver)** | `0.2.2` | aarch64 |
| <img src="assets/bitcoin-node-monitor.svg" width="36" alt=""> **[Bitcoin Node Monitor](bitcoin-node-monitor)** | `0.2.0-beta.1` | aarch64, amd64 |

- **[Powerline2MQTT](powerline2mqtt):** Monitor HomePlug networks and physical link quality.
- **[Infrastructure HA Monitor](infrastructure-ha-monitor):** Correlate infrastructure incidents across Linux hosts.
- **[Pironman IR Receiver](pironman-ir-receiver):** Receive infrared signals locally on Pironman 5 Max.
- **[Bitcoin Node Monitor](bitcoin-node-monitor):** Monitor an existing Bitcoin Core node via MQTT.

<!-- app-catalog:end -->

## Choose the right app

### Powerline2MQTT

Understand your HomePlug AV/AV2 network without relying on
adapter IP addresses or vendor cloud services.

- Physical link rates and adapter discovery
- Connectivity and bridge diagnostics
- Automatic Home Assistant MQTT discovery
- Compatible Ethernet interfaces required
- G.hn is not supported

[Installation and configuration](powerline2mqtt/DOCS.md) ·
[Source project](https://github.com/ChristophKomenda/powerline2mqtt) ·
[Changelog](powerline2mqtt/CHANGELOG.md)

### Infrastructure HA Monitor

Understand infrastructure incidents across multiple Linux hosts.

- Cross-host MQTT incident correlation
- Persistent incident history
- Requires two external Linux monitoring agents
- Experimental Home Assistant OS distribution

[Installation and configuration](infrastructure-ha-monitor/DOCS.md) ·
[Source project](https://github.com/ChristophKomenda/infrastructure-ha-monitor)

### Pironman IR Receiver

Use the Pironman 5 Max infrared receiver with Home Assistant.

- Local infrared reception
- HAIR event support
- Optional Pironman HACS integration
- Receive-only operation
- Requires a compatible LIRC device

[Installation and requirements](pironman-ir-receiver/README.md) ·
[Source project](https://github.com/ChristophKomenda/home-assistant-addon) ·
[Related HACS integration](https://github.com/ChristophKomenda/pironman5-homeassistant-container)

### Bitcoin Node Monitor

Understand the health of an existing Bitcoin Core node
with Remote Node Intelligence.

- Diagnostic health assessments and recommendations
- Adaptive synchronization and backlog analysis
- Optional local SQLite observation history
- RPC collection-duration baselines
- 38 MQTT discovery entities
- Optional native companion and dashboard
- Restricted RPC access and TLS support
- No privileged container or Docker socket required

The optional native companion is included in the HACS default catalog.
Install it separately through HACS while the monitor app is running and
connected to MQTT; then add Bitcoin Node Monitor under Devices & services.

[HACS integration quick-start](https://github.com/ChristophKomenda/bitcoin-node-monitor#install-the-home-assistant-integration-hacs) ·
[Companion requirements and migration](https://github.com/ChristophKomenda/bitcoin-node-monitor/blob/main/docs/home-assistant-companion.md)

Full Home Assistant OS runtime validation remains pending.

[Installation and security](bitcoin-node-monitor/DOCS.md) ·
[Source project](https://github.com/ChristophKomenda/bitcoin-node-monitor) ·
[Changelog](bitcoin-node-monitor/CHANGELOG.md)

## Native integrations and companions

These projects complement the apps above. They are
installed separately, not distributed as Supervisor apps
by this repository.

| Project | Purpose |
| --- | --- |
| [Infrastructure NOC](https://github.com/ChristophKomenda/infrastructure-noc) | Central infrastructure monitoring and operational dashboards |
| [Pironman 5 Integration](https://github.com/ChristophKomenda/pironman5-homeassistant-container) | Local Raspberry Pi hardware monitoring and supported controls |
| [Windows2MQTT](https://github.com/ChristophKomenda/windows2mqtt) | Windows endpoint monitoring through a host agent |
| [Powerline2MQTT](https://github.com/ChristophKomenda/powerline2mqtt) | Network monitoring and native companion functionality |
| [Infrastructure HA Monitor](https://github.com/ChristophKomenda/infrastructure-ha-monitor) | Infrastructure monitoring and cross-host correlation |
| [Bitcoin Pi Node](https://github.com/ChristophKomenda/bitcoin-pi-node) | Local Node Intelligence and native companion |
| [Bitcoin Node Monitor](https://github.com/ChristophKomenda/bitcoin-node-monitor) | Remote Node Intelligence and native companion |
| [Linux DNAT Bridge](https://github.com/ChristophKomenda/linux-dnat-bridge) | Secure connectivity intelligence and native Home Assistant integration |
| [Linux Firewall Monitor](https://github.com/ChristophKomenda/linux-firewall-monitor) | Multi-host firewall and SSH security assessment via MQTT |

Consult each upstream project for its supported
installation methods, HACS availability, version and
runtime validation status.

Infrastructure NOC provides a potential central overview
for the wider ecosystem. Direct compatibility with
individual products must be validated separately.

<!-- ecosystem-releases:begin -->

## Upstream release overview

Find the current published releases across the ecosystem.

Snapshot: **2026-12-29**

| Project | Stable release | Latest preview |
| --- | --- | --- |
| [Pironman 5 Integration](https://github.com/ChristophKomenda/pironman5-homeassistant-container) | [`v1.14.0`](https://github.com/ChristophKomenda/pironman5-homeassistant-container/releases/tag/v1.14.0) | [`v1.15.0-alpha.1`](https://github.com/ChristophKomenda/pironman5-homeassistant-container/releases/tag/v1.15.0-alpha.1) |
| [Python Pironman SDK](https://github.com/ChristophKomenda/python-pironman) | [`v1.0.1`](https://github.com/ChristophKomenda/python-pironman/releases/tag/v1.0.1) | [`v1.1.0-alpha.1`](https://github.com/ChristophKomenda/python-pironman/releases/tag/v1.1.0-alpha.1) |
| [Infrastructure HA Monitor](https://github.com/ChristophKomenda/infrastructure-ha-monitor) | [`v1.5.3`](https://github.com/ChristophKomenda/infrastructure-ha-monitor/releases/tag/v1.5.3) | — |
| [Infrastructure NOC](https://github.com/ChristophKomenda/infrastructure-noc) | [`v1.1.2`](https://github.com/ChristophKomenda/infrastructure-noc/releases/tag/v1.1.2) | [`v1.4.0-rc.3`](https://github.com/ChristophKomenda/infrastructure-noc/releases/tag/v1.4.0-rc.3) |
| [Powerline2MQTT](https://github.com/ChristophKomenda/powerline2mqtt) | [`v0.2.2`](https://github.com/ChristophKomenda/powerline2mqtt/releases/tag/v0.2.2) | [`v0.4.0-rc.1`](https://github.com/ChristophKomenda/powerline2mqtt/releases/tag/v0.4.0-rc.1) |
| [Windows2MQTT](https://github.com/ChristophKomenda/windows2mqtt) | [`v0.4.2`](https://github.com/ChristophKomenda/windows2mqtt/releases/tag/v0.4.2) | — |
| [Bitcoin Pi Node](https://github.com/ChristophKomenda/bitcoin-pi-node) | [`v0.3.2`](https://github.com/ChristophKomenda/bitcoin-pi-node/releases/tag/v0.3.2) | — |
| [Bitcoin Node Monitor](https://github.com/ChristophKomenda/bitcoin-node-monitor) | [`v0.2.2`](https://github.com/ChristophKomenda/bitcoin-node-monitor/releases/tag/v0.2.2) | — |
| [Linux DNAT Bridge](https://github.com/ChristophKomenda/linux-dnat-bridge) | [`v0.5.2`](https://github.com/ChristophKomenda/linux-dnat-bridge/releases/tag/v0.5.2) | — |
| [Linux Firewall Monitor](https://github.com/ChristophKomenda/linux-firewall-monitor) | [`v0.2.1`](https://github.com/ChristophKomenda/linux-firewall-monitor/releases/tag/v0.2.1) | — |

Stable upstream releases do not automatically imply
stable Supervisor packaging, hardware compatibility
or official HACS catalog availability.

The Supervisor app catalog is maintained separately
and may use different package versions. In particular,
Bitcoin Node Monitor's v0.2.2 upstream integration release retains the
experimental Supervisor package version 0.2.0-beta.1.

<!-- ecosystem-releases:end -->

## HACS distribution status

Native integrations and companions are maintained in
their independent upstream repositories.

They are not automatically installed when adding
this Supervisor app repository.

| Integration | Stable release | Default catalog status | Open in HACS / Marketplace |
| --- | --- | --- | --- |
| [Pironman 5](https://github.com/ChristophKomenda/pironman5-homeassistant-container) | v1.14.0 | [Included](https://github.com/hacs/default/pull/12242) | [Open repository](https://my.home-assistant.io/redirect/marketplace_repository/?owner=ChristophKomenda&repository=pironman5-homeassistant-container&category=integration) |
| [Powerline2MQTT](https://github.com/ChristophKomenda/powerline2mqtt) | v0.2.2 | [Included](https://github.com/hacs/default/pull/15285) | [Open repository](https://my.home-assistant.io/redirect/marketplace_repository/?owner=ChristophKomenda&repository=powerline2mqtt&category=integration) |
| [Infrastructure NOC](https://github.com/ChristophKomenda/infrastructure-noc) | v1.1.2 | [Included](https://github.com/hacs/default/pull/15895) | [Open repository](https://my.home-assistant.io/redirect/marketplace_repository/?owner=ChristophKomenda&repository=infrastructure-noc&category=integration) |
| [Infrastructure HA Monitor](https://github.com/ChristophKomenda/infrastructure-ha-monitor) | v1.5.3 | [Included](https://github.com/hacs/default/pull/15899) | [Open repository](https://my.home-assistant.io/redirect/marketplace_repository/?owner=ChristophKomenda&repository=infrastructure-ha-monitor&category=integration) |
| [Windows2MQTT](https://github.com/ChristophKomenda/windows2mqtt) | v0.4.2 | [Included](https://github.com/hacs/default/pull/15900) | [Open repository](https://my.home-assistant.io/redirect/marketplace_repository/?owner=ChristophKomenda&repository=windows2mqtt&category=integration) |
| [Bitcoin Pi Node](https://github.com/ChristophKomenda/bitcoin-pi-node) | v0.3.2 | [Included](https://github.com/hacs/default/pull/15901) | [Open repository](https://my.home-assistant.io/redirect/marketplace_repository/?owner=ChristophKomenda&repository=bitcoin-pi-node&category=integration) |
| [Bitcoin Node Monitor](https://github.com/ChristophKomenda/bitcoin-node-monitor) | v0.2.2 | [Included](https://github.com/hacs/default/pull/16389) | [Open repository](https://my.home-assistant.io/redirect/marketplace_repository/?owner=ChristophKomenda&repository=bitcoin-node-monitor&category=integration) |
| [Linux DNAT Bridge](https://github.com/ChristophKomenda/linux-dnat-bridge) | v0.5.2 | [Included](https://github.com/hacs/default/pull/16172) | [Open repository](https://my.home-assistant.io/redirect/marketplace_repository/?owner=ChristophKomenda&repository=linux-dnat-bridge&category=integration) |
| [Linux Firewall Monitor](https://github.com/ChristophKomenda/linux-firewall-monitor) | v0.2.1 | [Included](https://github.com/hacs/default/pull/16390) | [Open repository](https://my.home-assistant.io/redirect/marketplace_repository/?owner=ChristophKomenda&repository=linux-firewall-monitor&category=integration) |

Status recorded on December 29, 2026.

**All nine submitted integrations are included in the HACS default catalog.**
No HACS submissions remain open.

**December 28–29 milestone:** Infrastructure NOC, Infrastructure HA Monitor,
Linux DNAT Bridge, Linux Firewall Monitor and Bitcoin Node Monitor joined
the default catalog. Catalog inclusion does not imply HAOS app availability,
a new live installation test or completed hardware validation.

### Install the right integration

1. Open the individual upstream repository.
2. Review Home Assistant version requirements.
3. Review host service and hardware requirements.
4. Search HACS for the integration and follow its upstream setup guide.
5. Restart Home Assistant when required.
6. Configure the integration and verify expected entities.

Use the distribution mechanism supported by your
Home Assistant version.

Official default catalog inclusion, custom repository
compatibility and successful runtime installation
are distinct milestones.

## Recent maintenance releases

- **Infrastructure NOC v1.1.2:** Saved discovery filters can now be cleared in the options flow. Minimal backport to stable v1.1.1; 40 regression tests and 6/6 CI jobs passed. The earlier v1.1.1 isolated Home Assistant test passed fresh setup and upgrade; no new runtime test for v1.1.2 is claimed. [Release notes](https://github.com/ChristophKomenda/infrastructure-noc/releases/tag/v1.1.2) · [v1.1.1 runtime evidence](https://github.com/ChristophKomenda/infrastructure-noc/actions/runs/51796718852).
- **Infrastructure HA Monitor v1.5.3:** MQTT discovery reports the installed Linux agent version instead of a hard-coded value; 462 local unit tests passed. The experimental Supervisor package remains 0.1.0-alpha.2; no new runtime validation. [Release notes](https://github.com/ChristophKomenda/infrastructure-ha-monitor/releases/tag/v1.5.3).
- **Linux DNAT Bridge v0.5.2:** Native options-flow reload handling prevents duplicate reloads during reauthentication and reconfiguration; validation details below.
- **Bitcoin Node Monitor v0.2.2:** Unique custom integration domain `ck_bitcoin_node_monitor` avoids a Home Assistant Core domain conflict. Existing MQTT Discovery identifiers remain unchanged; existing companion entries require [manual migration](https://github.com/ChristophKomenda/bitcoin-node-monitor/blob/main/docs/home-assistant-companion.md#upgrading-from-v021-or-earlier). [Release](https://github.com/ChristophKomenda/bitcoin-node-monitor/releases/tag/v0.2.2).
- **Linux Firewall Monitor v0.2.1:** Clarified collector installation, MQTT and HACS setup; added an isolated sensor lifecycle test. [Release](https://github.com/ChristophKomenda/linux-firewall-monitor/releases/tag/v0.2.1).

## Featured stable release: Linux DNAT Bridge

**Preserve connectivity. Detect failures.
Restore confidence.**

[![Stable release](https://img.shields.io/github/v/release/ChristophKomenda/linux-dnat-bridge?label=stable)](https://github.com/ChristophKomenda/linux-dnat-bridge/releases/latest)
[![HACS validation](https://github.com/ChristophKomenda/linux-dnat-bridge/actions/workflows/hacs-validation.yml/badge.svg)](https://github.com/ChristophKomenda/linux-dnat-bridge/actions/workflows/hacs-validation.yml)

Linux DNAT Bridge provides local-first diagnostics
for private IPv4 connectivity and forwarding boundaries.

It combines standalone Linux tooling with a secure,
read-only HTTPS API and a native Home Assistant
monitoring integration.

### Connectivity intelligence

- Direct and redirected TCP observations.
- Historical connectivity diagnostics.
- Flapping and instability detection.
- Independent multi-host monitoring.
- Dynamic entity discovery.
- Automatic authentication recovery.
- Native responsive connectivity dashboard.

### Release-specific validation

| Quality milestone | Result |
| --- | ---: |
| v0.5.2 core regression | 156/156 |
| v0.5.2 Home Assistant client contract tests | 20/20 |
| v0.5.2 frontend tests | 18/18 |
| v0.5.2 release CI | 9/9 |
| v0.5.0 HA Container 2026.11.1 | 29/29 runtime checks |
| v0.5.0 HA Container 2026.12.0 | 29/29 runtime checks |
| HACS and Hassfest | Passed |

v0.5.2 uses Home Assistant's native options reload mechanism
and removes the redundant entry update listener.
The earlier v0.5.0 runtime validation used isolated ARM64
Docker environments and synthetic observations; no new
runtime or hardware validation is claimed for v0.5.2.

The native integration requires a compatible
Linux host service, a trusted HTTPS certificate
and a read-only bearer token.

Actual HACS installation, HAOS runtime and
integrated Lovelace rendering remain unverified.

Experimental firewall mutation is not recommended
for production migration.

Linux DNAT Bridge is not packaged as a Supervisor
app by this repository.

[Explore Linux DNAT Bridge](https://github.com/ChristophKomenda/linux-dnat-bridge) ·
[Stable release](https://github.com/ChristophKomenda/linux-dnat-bridge/releases/tag/v0.5.2) ·
[Runtime evidence](https://github.com/ChristophKomenda/linux-dnat-bridge/blob/main/docs/validation/extended-runtime-reliability.md) ·
[Integration documentation](https://github.com/ChristophKomenda/linux-dnat-bridge/blob/main/docs/home-assistant.md)

## Featured release: Linux Firewall Monitor

**Observe security posture. Detect drift. Stay informed.**

[![Release](https://img.shields.io/github/v/release/ChristophKomenda/linux-firewall-monitor)](https://github.com/ChristophKomenda/linux-firewall-monitor/releases/latest)
[![License](https://img.shields.io/github/license/ChristophKomenda/linux-firewall-monitor)](https://github.com/ChristophKomenda/linux-firewall-monitor)

Linux Firewall Monitor combines an independent Linux host
collector with a native Home Assistant integration for
local-first security observability.

### Security intelligence

- **Security posture assessment:** Firewall policies,
  UFW status and SSH configuration.
- **Configuration drift detection:** Recognize changes
  against a known configuration baseline.
- **Docker security awareness:** Identify configurations
  requiring additional firewall review.
- **Multi-host monitoring:** Independent security
  summaries for multiple Linux systems via MQTT.
- **Availability and recovery:** Detect stale telemetry
  and recover when fresh observations arrive.
- **Native Home Assistant experience:** Config flow,
  device entities and English/German translations.

### Historical v0.2.0 validation

| Quality milestone | Result |
| --- | ---: |
| Regression tests | 13/13 |
| Feature-branch CI | 8/8 |
| Main-branch CI | 4/4 |
| Isolated runtime checks | 21/21 |
| Availability timeout | 300.3 seconds |
| HACS and Hassfest | Passed |

Runtime validation was performed with synthetic MQTT
observations in isolated Home Assistant Container
2026.12.2 test environments.

### Installation and compatibility

- Home Assistant 2026.12.0 or later.
- Separately installed Linux host collector.
- Compatible MQTT broker.
- Native integration included in the HACS default catalog.

The v0.2.1 maintenance release addresses installation documentation.
Fresh HACS installation, integration unload/reload and collector
upgrade validation remain pending.

The collector is read-only by application design,
but requires privileged host access. This is not an
enforced privilege boundary or security certification.

Review MQTT security and host permissions before deployment.

Linux Firewall Monitor is not distributed as a
Supervisor app by this repository.

[Explore Linux Firewall Monitor](https://github.com/ChristophKomenda/linux-firewall-monitor) ·
[Release v0.2.1](https://github.com/ChristophKomenda/linux-firewall-monitor/releases/tag/v0.2.1) ·
[Installation and documentation](https://github.com/ChristophKomenda/linux-firewall-monitor#readme)

## Host-based tools

Some applications need to run on the operating system
that owns the hardware, network or service being monitored.

- [Windows2MQTT](https://github.com/ChristophKomenda/windows2mqtt):
  Windows endpoint agent.
- [Bitcoin Pi Node](https://github.com/ChristophKomenda/bitcoin-pi-node):
  Bitcoin Core deployment and local telemetry.
- [Infrastructure HA Monitor](https://github.com/ChristophKomenda/infrastructure-ha-monitor):
  Linux monitoring agents.
- [Linux DNAT Bridge](https://github.com/ChristophKomenda/linux-dnat-bridge):
  Linux forwarding and connectivity diagnostics.
  Stable v0.5.2 includes a native read-only
  Home Assistant monitoring integration.
  Review upstream requirements before making firewall changes.
- [Linux Firewall Monitor](https://github.com/ChristophKomenda/linux-firewall-monitor):
  Linux firewall posture, SSH configuration and
  configuration drift monitoring.
  The host collector is installed separately.
- [Linux Dual WAN Failover](https://github.com/fidpa/linux-dual-wan-failover):
  Independent upstream project for resilient Linux
  connectivity, with community contributions.

Host tools are not automatically installed when adding
this Home Assistant app repository.

## Developer tools

Build integrations and validate device compatibility.

### Python Pironman SDK & API Conformance Toolkit

**Build. Validate. Ship with confidence.**

- Asynchronous Python SDK for supported Pironman hardware
- API contract and compatibility validation
- Vendor API release comparisons
- Reusable developer and integration tooling

[GitHub project](https://github.com/ChristophKomenda/python-pironman)
· [PyPI package](https://pypi.org/project/python-pironman/)

The SDK is a Python package, not a Supervisor app.
The Ultra/PiPower 5 alpha tags are development previews, not stable hardware
support claims. Physical validation remains outstanding.

## Hardware and API compatibility

The Pironman ecosystem connects physical hardware,
native integrations and reusable developer tooling.

The published Python SDK and API Conformance Toolkit
help developers assess supported hardware APIs,
document compatibility and reproduce validation results.

Hardware-specific support is documented by the
individual upstream projects.

New hardware evaluation does not automatically imply
integration compatibility or completed validation.

[Python SDK](https://github.com/ChristophKomenda/python-pironman) ·
[API conformance tooling](https://github.com/ChristophKomenda/python-pironman) ·
[Pironman integration](https://github.com/ChristophKomenda/pironman5-homeassistant-container)

## Distribution boundaries

| Distribution | Installation |
| --- | --- |
| HAOS apps | Add this repository to the Supervisor app store |
| Native integrations | Follow the individual upstream HACS or manual installation instructions |
| Host agents | Install on the supported external operating system |
| Developer tools | Follow upstream Python package documentation |

Only the apps in the generated app catalog are
synchronized, packaged and validated by this repository.

Linked projects maintain independent release channels,
dependencies, documentation and validation evidence.

## Quick start

### 1. Add the repository

[Open Home Assistant and add this repository](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2FChristophKomenda%2Fhome-assistant-apps)

Alternatively, add the following repository URL manually
in the Home Assistant OS app store:

```text
https://github.com/ChristophKomenda/home-assistant-apps
```

### 2. Choose an app

Review the compatibility requirements and validation status
before installing.

### 3. Configure and start

Open the app documentation, configure required connections
and credentials, then start the app.

### 4. Verify the result

Review the app logs and check that the expected MQTT devices
or Home Assistant events appear.

If something does not work, follow the
[troubleshooting guide](docs/troubleshooting.md).

## Compatibility and readiness

| App | Prerequisites | Validation evidence |
| --- | --- | --- |
| Powerline2MQTT | MQTT, compatible HomePlug hardware, physical Ethernet interface | RC.2 tested on ARM64 Docker; HAOS experimental |
| Infrastructure HA Monitor | MQTT and two Linux agents | HAOS runtime validation pending |
| Pironman IR Receiver | Pironman 5 Max, LIRC, supported HA version | Independently tested upstream; central packaging not runtime validated |
| Bitcoin Node Monitor | MQTT and securely reachable restricted Bitcoin RPC | Live RPC and HAOS validation pending |

> [!IMPORTANT]
> This is an independent community repository, not an official
> Home Assistant or SunFounder app store. Build validation does
> not imply successful installation or hardware runtime testing.

The app store requires a Supervisor-based environment,
such as Home Assistant OS. Home Assistant Container
users should follow the individual upstream projects for
supported standalone installation methods.

Never expose Bitcoin RPC directly to the internet.
Review device access and network permissions before installing.

## Migration from another repository

Apps installed from another repository have different Supervisor IDs.

1. Back up the current configuration.
2. Review migration requirements in the source documentation.
3. Stop the old app before starting its replacement.
4. Configure the new app.
5. Verify functionality before removing the old installation.

Avoid running duplicate MQTT collectors with the same node ID.

## Help improve this project

Testing on different hardware and installations is valuable.

- [Report a compatibility result](https://github.com/ChristophKomenda/home-assistant-apps/issues/new?template=compatibility.yml)
- [Report a distribution issue](https://github.com/ChristophKomenda/home-assistant-apps/issues/new?template=distribution.yml)
- [Request an improvement](https://github.com/ChristophKomenda/home-assistant-apps/issues/new?template=feature.yml)
- [Contributing guidelines](CONTRIBUTING.md)

Please do not include passwords, tokens or private network
information in public reports.

## Updates and validation

Published upstream releases are checked daily and on manual workflow dispatch. Updates generate reviewable pull requests and never merge automatically. Powerline2MQTT and Bitcoin Node Monitor accept newer prereleases until a stable version is installed; the IR receiver accepts stable `pironman-ir-v*` releases only.

- [Pinned upstream sources](SOURCES.md) and [`sources.lock.json`](sources.lock.json) record exact versions, commits and content hashes.
- Static CI validates package syntax and provenance; separate native ARM64/AMD64 Docker build checks cover declared architectures. These are build checks, not hardware or HAOS runtime tests.
- For automated update PRs, manually dispatch the build workflow on the update branch if no CI runs appear. Review results, permissions, license obligations and runtime compatibility before merging.
- App directories are upstream-owned: make app fixes and in-store icon changes in the source projects. Repository presentation artwork is kept outside imported app folders to preserve their hashes.
- No prebuilt images are published by this repository. Dependency redistribution obligations must be reviewed before image publication.

## Support

Report app-specific issues in the linked source project; report distribution or synchronization issues [here](https://github.com/ChristophKomenda/home-assistant-apps/issues). See [contributing](CONTRIBUTING.md) and [security](SECURITY.md).

## Licensing

Each app retains its original license and copyright notices. See its directory. Repository artwork is original to this project; see [asset license](assets/LICENSE.md).

Maintained by [Christoph Komenda](https://github.com/ChristophKomenda).

<!-- github-seo:begin -->

## Frequently asked questions — quick answers

### How do I install these Home Assistant community apps?

Use the repository installation link and follow the [Quick start](#quick-start) section. Review each app’s validation status and documentation first.

### Are all apps production-ready on Home Assistant OS?

Not necessarily. The app catalog documents validation status separately for each app; experimental packaging is not equivalent to runtime validation.

### Can I use these tools with Home Assistant Container?

Yes, where supported by the individual upstream project.
Home Assistant Container does not provide the Supervisor
app store. Follow the relevant native integration, standalone
container or host-agent installation instructions.

### Are all integrations available in the default HACS catalog?

Yes. All nine native integrations submitted by this ecosystem are included
in the HACS default catalog as of December 29, 2026.
Follow each upstream installation guide for its dependencies and requirements.

Supervisor apps, host agents and the Python SDK have separate distribution channels.

### Can I monitor multiple Linux hosts with Home Assistant?

Infrastructure HA Monitor provides cross-host monitoring
and incident correlation. Infrastructure NOC provides a
central infrastructure monitoring interface.

Check the individual projects for supported deployment
methods and integration compatibility.

### Can I monitor Powerline adapters with Home Assistant?

Powerline2MQTT provides local monitoring and diagnostics
for supported HomePlug AV/AV2 adapters.

Review hardware compatibility before installation.
G.hn adapters are not supported.

### Can I monitor Bitcoin Core with Home Assistant?

Bitcoin Node Monitor focuses on an existing remote node.
Bitcoin Pi Node focuses on local node deployment and telemetry.

Both projects provide their own installation instructions,
security requirements and validation evidence.

### Can I monitor Linux endpoint connectivity?

Yes. Linux DNAT Bridge v0.5.2 provides standalone
Linux diagnostics and a native monitoring integration.

It supports independent HTTPS API hosts,
historical observations and connectivity dashboards.

The Home Assistant integration does not modify
firewall rules.

### Can I monitor Linux firewall security with Home Assistant?

Yes. Linux Firewall Monitor provides MQTT-based multi-host
security assessments, configuration drift detection and
Docker firewall review indicators.

The native integration is HACS-compatible and requires
a separately installed Linux host collector.

It monitors security configuration without modifying
firewall rules. The integration is included in the HACS default catalog.

### Are stable integrations the same as stable apps?

No. Independent upstream releases and Supervisor
app packages have separate versions and validation
requirements.

Review both the upstream release notes and the
app-specific compatibility information.

### How many integrations are in the HACS default catalog?

At the December 29, 2026 snapshot, nine integrations
are included and no HACS submissions remain open.

See the [distribution overview](#hacs-distribution-status)
for individual project status.

### Does this repository require cloud services?

The ecosystem is designed around local hardware,
local services and self-hosted infrastructure.
Individual project requirements may vary.

<!-- github-seo:end -->

<!-- github-sponsors:begin -->

## Support open-source development

[![Sponsor on GitHub](https://img.shields.io/badge/Sponsor-GitHub-ea4aaa?logo=githubsponsors&logoColor=white)](https://github.com/sponsors/ChristophKomenda)

If you find this project useful, consider supporting its continued development, testing, documentation and maintenance.

[Become a GitHub Sponsor](https://github.com/sponsors/ChristophKomenda)

Sponsorship is voluntary and helps support sustainable,
local-first open-source development.

<!-- github-sponsors:end -->
