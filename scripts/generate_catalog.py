#!/usr/bin/env python3
"""Generate the public app catalog from pinned app metadata."""

import argparse
import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
START = "<!-- app-catalog:begin -->"
END = "<!-- app-catalog:end -->"

APPS = {
    "powerline2mqtt": (
        "Powerline2MQTT",
        "powerline2mqtt.svg",
        "Monitor HomePlug networks and physical link quality.",
    ),
    "infrastructure-ha-monitor": (
        "Infrastructure HA Monitor",
        "infrastructure-ha-monitor.svg",
        "Correlate infrastructure incidents across Linux hosts.",
    ),
    "pironman-ir-receiver": (
        "Pironman IR Receiver",
        "pironman-ir-receiver.svg",
        "Receive infrared signals locally on Pironman 5 Max.",
    ),
    "bitcoin-node-monitor": (
        "Bitcoin Node Monitor",
        "bitcoin-node-monitor.svg",
        "Monitor an existing Bitcoin Core node via MQTT.",
    ),
}

def generate():
    lock = json.loads(
        (ROOT / "sources.lock.json").read_text()
    )

    if set(lock) != set(APPS):
        raise ValueError("Catalog metadata differs from lock")

    lines = [
        START,
        "",
        "| App | Version | Architecture |",
        "| --- | --- | --- |",
    ]

    for slug, (name, icon, description) in APPS.items():
        entry = lock[slug]
        config = yaml.safe_load(
            (ROOT / slug / "config.yaml").read_text()
        )

        version = str(config["version"])

        if version != entry["version"]:
            raise ValueError(f"{slug}: version mismatch")

        arch = ", ".join(config["arch"])

        if not (ROOT / "assets" / icon).is_file():
            raise ValueError(f"{slug}: missing icon")

        lines.append(
            f'| <img src="assets/{icon}" width="36" '
            f'alt=""> **[{name}]({slug})** '
            f'| `{version}` | {arch} |'
        )

    lines.append("")

    for slug, (name, _, description) in APPS.items():
        lines.append(f"- **[{name}]({slug}):** {description}")

    lines.extend(["", END])
    return "\n".join(lines)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    path = ROOT / "README.md"
    original = path.read_text()

    if original.count(START) != 1 or original.count(END) != 1:
        raise ValueError("Expected exactly one catalog block")

    pattern = re.escape(START) + r".*?" + re.escape(END)

    updated = re.sub(
        pattern,
        lambda _: generate(),
        original,
        flags=re.DOTALL,
    )

    if args.check:
        if original != updated:
            raise SystemExit(
                "Catalog outdated: run scripts/generate_catalog.py"
            )
        print("Catalog is current.")
    else:
        path.write_text(updated)
        print("Catalog generated.")

if __name__ == "__main__":
    main()
