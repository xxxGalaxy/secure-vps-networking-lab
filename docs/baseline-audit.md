# Read-only defensive baseline audit

**Date:** 2026-11-28 (owner-provided terminal output). **Scope:** personally administered Debian 12 VPS. **Method:** owner executed local, read-only configuration and metadata checks; the repository authoring assistant reviewed the supplied output. No independent remote access, exploit testing, service restart, configuration change or remediation was performed. Nonstandard management ports and host identifiers are omitted from public evidence.

| ID | Check | Result | Evidence boundary |
| --- | --- | --- | --- |
| ST-001 | SSH authentication and file permissions | Pass for checked syntax, key-only policy and key-file modes; review optional forwarding | `sshd -t`, `sshd -T`, `stat`; effective settings for an actual remote connection and authentication behavior not tested |
| ST-002 | Management listener exposure | Review required | Two x-ui wildcard TCP listeners have matching IPv4/IPv6 UFW allow rules; upstream filtering, exact roles, TLS and authentication unverified |
| ST-003 | Container configuration | Partial pass | No privileged containers or explicit added capabilities; application published only to loopback; database/cache no host mappings. Effective network isolation not tested |
| ST-004 | Sensitive file permissions | Partial pass | Current Xray configuration, panel database, WireGuard keys and application environment file mode 0600. Historical Xray configuration mode 0640; group membership and Compose file contents not checked |
| ST-005 | Intrusion prevention policy | Observed | Fail2ban jail parameters and earlier counters recorded; filter accuracy and ban enforcement not independently tested |
| ST-006 | External exposure validation | Pending | Requires owner-authorized low-volume connectivity checks; no brute-force testing |
| ST-007 | Remediation and regression | Pending | No changes applied |

## Review observations

- SSH permits root public-key login. Password, keyboard-interactive and empty-password authentication are disabled. X11 and TCP forwarding are enabled; these are review items only if not required by the owner. The authorized keys file and its directory have restrictive modes.
- x-ui is running; its systemd User and Group settings are empty, which warrants checking the actual process identity (default system-service behavior is root unless otherwise configured). Two nonstandard wildcard listeners are permitted by UFW. Determine their roles before altering access.
- All three containers are non-privileged, with no explicitly added capabilities and writable root filesystems. The application specifies `no-new-privileges:true`; the other two do not explicitly specify it. Null settings do not prove the absence of other runtime restrictions. The `DOCKER-USER` chain exists and has no explicit rules in the reported output; this alone does not establish ineffective filtering.
- The historical standalone Xray config is readable by its owning group; the current generated config is owner-only. The Compose manifest has mode 0644, which is acceptable only if it does not contain secrets requiring restricted access. No file contents were reviewed in this check.
- The SSH jail has maxretry 5, findtime 600 seconds and bantime 600 seconds. The panel-related jail has maxretry 1, findtime 32 seconds and bantime 1800 seconds. These are configured values, not measured detection or protection effectiveness.

## Follow-up without configuration changes

1. Identify panel and subscription listener roles in the owner's existing management interface; do not publish login paths, domains or tokens.
2. Check actual service process user and group, and the historical Xray file's owning group membership. Review only the presence of inline secrets in the Compose file, never their values.
3. Review log retention and certificate expiry using metadata only. If an external reachability check is needed, limit it to the owner's known service ports and a single attempt per port from an authorized device; do not test repeated failed logins on the production server.
4. Before any remediation, establish a working independent recovery console, preserve a private backup and document the rollback. Test in a separate lab where feasible.

This audit is a defensive configuration baseline, not a penetration test, vulnerability disclosure, or claim of CVP eligibility.
