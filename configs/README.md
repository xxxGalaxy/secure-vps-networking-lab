# Configuration recovery

The original deployment script and historical standalone Xray configuration backups remain on the VPS. The owner confirms migration to 3x-ui; a nonsecret protocol inventory of the generated configuration has been supplied. No raw live configuration or credentials are published here. The historical source was supplied and is archived as non-executable text in `archive/`. Its actual runtime configuration and any generated credentials remain private. Do not export the raw 3x-ui database. WireGuard tools and mode-0600 key files are present, but no host kernel link was observed; a userspace WireGuard outbound is present in the generated Xray configuration; live routing and peer connectivity remain unverified.

## Generated configuration inventory

Source: owner-provided summary of `/usr/local/x-ui/bin/config.json`. Inbounds: `tunnel` (no security field reported), `vless` (`reality`). Outbounds: `freedom`, `blackhole`, `wireguard`, `vless`. Tags, routing rules, peer settings and credentials were not supplied. This is not a deployable configuration or a verified traffic path.
