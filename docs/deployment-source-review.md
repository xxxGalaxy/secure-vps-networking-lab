# Historical deployment script: static security review

## Provenance and scope

The owner supplied the historical `deploy-reality.sh` source after reporting a migration from standalone Xray to 3x-ui. It is archived as text. It implements a VLESS/REALITY transport deployment, not a WireGuard installation. Findings below are based on reading the source; they are not confirmed vulnerabilities or results of exploit testing. The source has passed a Bash syntax check only.

## Implemented operations

| Area | Behavior in historical source |
| --- | --- |
| Host setup | APT installs packages; attempts NTP synchronization. |
| SSH | Edits password and root-login settings and restarts SSH. |
| Firewall | Adds SSH and transport TCP allowances; enables UFW. |
| Software installation | Downloads and executes an upstream installer. |
| Cryptographic material | Generates or reuses X25519 keys, a UUID and a random short identifier. |
| Configuration | Writes JSON and invokes Xray's configuration checker. |
| Health checks | Checks service state, a TCP listener and an HTTP response. |
| Client provisioning | Prints connection parameters and client configuration to stdout. |

## Review findings and remediation proposals

| ID | Priority | Static observation | Defensive recommendation |
| --- | --- | --- | --- |
| SR-01 | High | Executes a remotely fetched installer without pinning or integrity verification; installation failure is ignored. | Review and verify an approved pinned release locally before running any installer. Fail closed on installation errors. |
| SR-02 | High | Changes SSH settings and restarts the service without a confirmed recovery session, effective configuration check or backup. | Keep an authorized recovery path, validate effective settings and back up before applying changes. |
| SR-03 | High | Rewrites the configuration directly; explicit restrictive permissions and an atomic validated replacement are absent. | Review ownership and permissions; validate a staged configuration before replacement. |
| SR-04 | High | Accepts credentials through command-line arguments and prints client credentials to stdout. | Avoid command-line secrets, shell history, captured terminal logs and publicly shared output; review existing credential exposure. |
| SR-05 | Medium | Reuses existing credentials by design; no rotation or revocation workflow is present. | Document credential lifecycle and revocation procedures. |
| SR-06 | Medium | The script does not explicitly enforce default-deny rules, and does not verify the effective firewall policy. | Inspect effective policy and authorized reachability separately. The current UFW defaults are independently observed, not established by this script. |
| SR-07 | Medium | NTP errors are ignored; service and listener checks alone cannot establish secure end-to-end operation. | Record synchronization status and distinguish health checks from security validation. |
| SR-08 | Medium | The configuration contains an empty short identifier alongside a generated identifier; access implications have not been assessed. | Review the installed version's authentication semantics and configuration against upstream documentation before making changes. |
| SR-09 | Low | The script obtains public address information from a third-party service. | Minimize external metadata disclosures; do not publish provisioning output. |

Priorities are preliminary review judgments, not CVSS scores. No remediation has been applied to the VPS. The historical script does not establish that WireGuard is active, that the current 3x-ui runtime uses the same configuration, or that an external security test has passed.
