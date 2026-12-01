# Troubleshooting

[Back to app catalog](../README.md) · [Deutsch](de.md)

## Repository does not appear

- Verify that your installation supports Supervisor apps.
- Check the repository URL.
- Review Supervisor logs for repository errors.

## App installation fails

- Check the supported CPU architecture.
- Review Supervisor and build logs.
- Confirm that required hardware is available.
- Check the app-specific documentation.

## MQTT entities do not appear

- Confirm that the broker is reachable.
- Verify authentication and TLS settings.
- Check the Home Assistant MQTT integration.
- Review discovery prefixes and node IDs.
- Avoid duplicate collectors with identical node IDs.

## Powerline adapters are missing

- Confirm HomePlug AV/AV2 compatibility.
- Verify the physical Ethernet interface.
- Review the required network permissions.
- G.hn adapters are not supported.

## Infrared events are missing

- Verify compatible Pironman 5 Max hardware.
- Confirm that the expected LIRC device is exposed.
- Check the configured event mode.

## Bitcoin RPC fails

- Verify the restricted RPC endpoint and credentials.
- Check the required server-side method permissions.
- Verify TLS certificates and network connectivity.
- Never expose Bitcoin RPC directly to the internet.

## Report an issue

Include the app version, HA version, CPU architecture,
expected result, actual result and sanitized logs.

Never publish credentials, tokens or sensitive configuration.

Report application-specific issues in the source project.
Report packaging and distribution issues in this repository.
