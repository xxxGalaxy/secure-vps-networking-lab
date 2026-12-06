# Secure VPS Networking Lab

**Version 0.5 · Read-only defensive security baseline of a personally administered VPS**

This repository documents a defensive security review of a Debian 12 VPS that I own and administer. It covers encrypted network transport, host access control, service isolation and security logging. Every finding states what was observed and what remains unverified.

> **VPS audit scope:** Only infrastructure I own and administer is in scope. There was no third-party testing, exploit development, vulnerability disclosure or CVE work. The VPS audit covers configuration and local observations.

---

## Additional defensive research

[WeatherKit v3.3.2 logging privacy review](evidence/weatherkit-v3.3.2/README.md) examines an open-source Loon plugin in an offline environment. The record includes pinned release assets, proposed changes to the plugin and its logging dependency, and test output.

## Why this exists

I first deployed this host with a one-off script, then migrated to a managed panel. This lab is the security follow-up. It answers what is actually exposed, what the deployment got wrong, and how to fix it safely without locking myself out.

## Environment

| Layer | Component | Status |
| --- | --- | --- |
| OS | Debian 12 (bookworm), x86_64 | Installed |
| Transport | Xray via 3x-ui: VLESS + REALITY on TCP 443 | Running. The generated configuration was inventoried; the loaded runtime configuration has not been independently verified. |
| Tunnel | WireGuard outbound (userspace, inside Xray) | Configured. Handshake and traffic are unverified. |
| Firewall | UFW | Active. Default-deny for inbound and routed traffic. |
| Intrusion prevention | Fail2ban (`sshd`, `3x-ipl` jails) | Active |
| Remote access | OpenSSH | Key-only. Password, keyboard-interactive and empty-password login are disabled. |
| Applications | Docker: app, PostgreSQL 18, Redis 8 | App published on loopback only. Database and cache have no host port mappings. |
| Logging | Xray access-log archive service | Active. Retention has not been reviewed. |

The full component map is in [docs/architecture.md](docs/architecture.md).

## Work completed

### 1. Baseline configuration audit: [docs/baseline-audit.md](docs/baseline-audit.md)

| ID | Check | Result |
| --- | --- | --- |
| ST-001 | SSH authentication and key-file permissions | Pass (configuration level) |
| ST-002 | Management listener exposure | **Review required.** Two wildcard listeners are allowed by the firewall. |
| ST-003 | Container privileges and port publishing | Partial pass |
| ST-004 | Sensitive file permissions | Partial pass. One historical config is group-readable. |
| ST-005 | Fail2ban jail policy | Observed |
| ST-006 | External exposure validation | Pending |
| ST-007 | Remediation and regression testing | Pending |

### 2. Static security review of the original deployment script: [docs/deployment-source-review.md](docs/deployment-source-review.md)

Nine findings (SR-01 to SR-09). These are the main ones:

- **High:** The script runs a remotely fetched installer with no version pinning or integrity check, and ignores installation failure.
- **High:** It changes SSH settings and restarts sshd without a recovery session, validation or backup.
- **High:** It overwrites the configuration non-atomically and without explicit restrictive permissions.
- **High:** It accepts credentials as command-line arguments and prints client credentials to stdout.

Each finding includes a defensive remediation proposal. The script is archived as non-executable text in [archive/](archive/) for provenance only.

### 3. Host security review: [docs/security-review.md](docs/security-review.md)

This document prioritizes the open questions: wildcard management listeners, root key login, an HTTP allowance with no matching listener, Fail2ban filter accuracy, and log retention.

Fail2ban snapshot counters show **22,989** historical SSH failures and **1,335** bans. These are raw counters, not unique-attacker counts or measured detection rates.

### 4. Tooling: [scripts/collect-inventory.py](scripts/collect-inventory.py)

The script reads the host's state without changing anything. It lists listening sockets grouped as wildcard, loopback or specific-address, along with the state of selected services. It never prints IP addresses, keys, process command lines or full configurations.

```bash
sudo python3 scripts/collect-inventory.py
```

Review the output before sharing it.

## Roadmap

The full plan is in [docs/validation-plan.md](docs/validation-plan.md).

1. **Triage** the two wildcard management listeners. Confirm each one's role, its authentication and TLS, and whether it needs public exposure at all.
2. **Detection engineering:** review the Fail2ban filters and ban actions against my own SSH, panel and Xray logs.
3. **External validation:** run low-volume reachability checks against my own VPS from an authorized device. Each known service port gets one attempt, with no brute-force testing.
4. **Remediation:** take a private backup, confirm an independent recovery console, write down a rollback plan, apply the changes, then run regression checks.
5. **WireGuard:** verify peer connectivity and routing separately from configuration metadata.

## Methodology and evidence handling

- For the VPS audit, I ran every check on my own host as a local, read-only command. No service was restarted and no configuration was changed.
- [evidence/observations.md](evidence/observations.md) is a sanitized summary of terminal output. It is not an attested audit log.
- Hostnames, IP addresses, custom port numbers, keys, client identifiers, container IDs and raw logs are never published. See [SECURITY.md](SECURITY.md) and [.gitignore](.gitignore).
- Configuration-level results are kept separate from test results. An inventory is never presented as a test.

## Repository layout

```
├── README.md
├── SECURITY.md                     authorized scope and sensitive-data handling
├── archive/
│   └── deploy-reality.sh.txt       historical deployment script (non-executable)
├── configs/README.md               configuration recovery status
├── docs/
│   ├── architecture.md             component inventory (Mermaid)
│   ├── baseline-audit.md           ST-001 to ST-007
│   ├── deployment-source-review.md SR-01 to SR-09
│   ├── security-review.md          observed controls and review priorities
│   └── validation-plan.md          owner-authorized verification plan
├── evidence/observations.md        sanitized command-output summary
└── scripts/collect-inventory.py    read-only inventory helper
```

## Change history

- **v0.5:** Recorded five owner-executed read-only baseline checks (ST-001 to ST-005). Separated configuration findings from external tests and remediation. No changes were applied to the host.
- **v0.4:** Added the inventory of the generated 3x-ui configuration. Documented the difference between a configured userspace WireGuard outbound and a verified live tunnel.

## Author

WENXING HUANG · [GitHub @xxxGalaxy](https://github.com/xxxGalaxy)
