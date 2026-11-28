# Defensive configuration review

## Observed controls

- UFW is active with default-deny incoming and routed traffic; outgoing traffic is allowed. TCP allowances are configured for IPv4 and IPv6.
- Effective SSH settings disable password, keyboard-interactive and empty-password authentication and enable public-key authentication. Root login with keys remains permitted; maximum authentication attempts is six.
- Fail2ban is active with `sshd` and `3x-ipl` jails. SSH counters show 22,989 historical failures and 1,335 bans; 3x-ipl shows 23 failures and 22 bans. Both currently report zero failed attempts and zero bans. These are counters, not unique attacker counts, confirmed intrusions, or measured detection rates. Collection interval and filter accuracy are unknown.
- The application container publishes a port on loopback only; PostgreSQL and Redis have no published host port mappings. The stack uses a dedicated bridge. External reachability and Docker firewall interactions remain untested.
- Xray has TCP 443 and two loopback TCP listeners. x-ui has two wildcard TCP listeners with matching UFW allowances. Their exact service roles, authentication and external reachability remain unverified.
- Two WireGuard-related key files have mode 0600. No host WireGuard kernel link was observed. The generated Xray configuration includes a WireGuard outbound, consistent with a userspace implementation. Key contents, key rotation, peer connectivity and actual traffic remain unverified.
- IPv4 forwarding is enabled; IPv6 forwarding is disabled. These settings do not establish a working tunnel or secure routing.
- An access-log archive service is active; retention, permissions and coverage remain unknown.

## Review priorities

| Priority | Observation | Proposed review |
| --- | --- | --- |
| High | Two wildcard x-ui listeners with matching firewall allowances | Identify functions and authorized access; verify authentication, TLS and whether public exposure is necessary. |
| High | Root key login remains permitted | Assess dedicated administrative account and recovery access before changing settings. |
| Medium | Container port mappings observed | Validate intended external reachability and effective firewall rules. |
| Medium | HTTP allowance without a matching TCP listener in the snapshot | Determine whether needed for certificate renewal or another intermittent service. |
| Medium | Fail2ban counters without filter/action review | Inspect local filter, ban action, logging and retention; no detection-rate claim. |
| Medium | Log archive active | Review file permissions, rotation, retention and sensitive data handling. |
| Informational | Historical Xray configuration differs from runtime service owner | Historical source archived; generated protocol metadata recovered. Verify loaded configuration without exporting secrets. |
| Informational | WireGuard installed without a visible host link | Generated configuration includes a WireGuard outbound; verify actual operation separately. |

These are review questions, not proven vulnerabilities. Do not alter firewall, SSH or running services without owner approval and an independent recovery path.

See [historical source review](deployment-source-review.md) for additional code-level findings. None of the proposed changes have been applied to the VPS.

## Baseline audit update

The owner completed five local read-only checks on 2026-11-28. See [baseline audit](baseline-audit.md) for the evidence, configuration-level results and remaining review questions. Current generated Xray configuration and panel database have mode 0600. No remediation or external validation is claimed.
