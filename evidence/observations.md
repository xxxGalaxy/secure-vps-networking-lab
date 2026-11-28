# Observations from owner-provided terminal output

Collection date reported in the conversation: 2026-11-28. This is a sanitized summary of supplied terminal output, not an independently collected or cryptographically attested audit log.

- OS: Debian GNU/Linux 12 (bookworm), x86_64.
- Xray: 26.3.27; standalone `xray.service` inactive/disabled.
- WireGuard tools: 1.0.20210914; host interface listing returned no names; two key files with mode 0600 exist.
- Active/enabled services: Docker, Fail2ban, UFW, Xray access archive. nftables service inactive/disabled; this does not rule out nftables-backed firewall rules.
- UFW: logging low; incoming deny; outgoing allow; routed deny; five TCP allowances per IP family, including SSH, HTTP and HTTPS.
- Fail2ban: two loaded jails, `sshd` and `3x-ipl`.
- Docker: three healthy containers (application, PostgreSQL 18 Alpine, Redis 8 Alpine) and an application-specific bridge network.
- Historical standalone Xray config summary: one VLESS inbound on TCP 443 with REALITY, one configured client, VLESS and freedom outbounds, one routing rule, warning log level.
- IPv4 forwarding: 1; IPv6 forwarding: 0.
- An original REALITY deployment script and historical Xray configuration backups were located; the original script was later supplied and archived as described below.

## Follow-up runtime inventory (same reported date)

- `x-ui`: active and enabled; x-ui and Xray processes observed. Owner confirms migration from standalone Xray to 3x-ui.
- Xray: wildcard TCP 443, two loopback TCP listeners, one wildcard UDP socket. x-ui: two wildcard TCP listeners; custom port numbers omitted. The purpose of each listener and external reachability were not tested.
- No WireGuard kernel links were returned by `ip -o link show type wireguard`.
- Docker: application port published to loopback only; database and cache expose container ports but have no host port mappings in the supplied listing.
- Effective SSH settings: `permitrootlogin without-password`, `pubkeyauthentication yes`, `passwordauthentication no`, `kbdinteractiveauthentication no`, `permitemptypasswords no`, `maxauthtries 6`.

| Jail | Currently failed | Total failed | Currently banned | Total banned |
| --- | ---: | ---: | ---: | ---: |
| sshd | 0 | 22989 | 0 | 1335 |
| 3x-ipl | 0 | 23 | 0 | 22 |

Counters reflect the supplied snapshot; no collection window, unique IP count or controlled test results are available.

Excluded from publication: hostname, real addresses, keys, client identifiers, custom port values, container IDs, application identifiers, and raw logs.

## Historical source recovery

Owner supplied the original standalone `deploy-reality.sh` in chat. Archived as `archive/deploy-reality.sh.txt`. Local `bash -n` syntax validation passed. No server-side execution or independent provenance verification was performed. The source contains no WireGuard deployment logic.

## Generated 3x-ui configuration inventory

Owner-provided protocol-only output from `/usr/local/x-ui/bin/config.json`, reported 2026-11-28:

| Direction | Protocol | Security field reported |
| --- | --- | --- |
| Inbound | tunnel | None |
| Inbound | vless | reality |
| Outbound | freedom | Not collected |
| Outbound | blackhole | Not collected |
| Outbound | wireguard | Not collected |
| Outbound | vless | Not collected |

The configured WireGuard outbound is consistent with userspace tunneling; no kernel WireGuard link was observed. No peer settings, routing rules, handshake, or traffic measurements were supplied. The configuration inventory does not establish that the running process loaded this exact file. No secrets were collected.

## Read-only baseline audit (2026-11-28)

Owner-supplied terminal output summarized below. No raw secrets, host identifier, process IDs or nonstandard listener ports retained.

- SSH syntax: `sshd -t` passed. Effective reported settings: `maxauthtries 6`, `permitrootlogin without-password`, `pubkeyauthentication yes`, `passwordauthentication no`, `kbdinteractiveauthentication no`, `permitemptypasswords no`, `x11forwarding yes`, `allowtcpforwarding yes`. Modes: `/root/.ssh` 0700 root:root; authorized_keys 0600 root:root; sshd_config 0644 root:root.
- x-ui: active/running, NRestarts=0, systemd User/Group unspecified. Two wildcard x-ui TCP listeners have corresponding UFW allow rules for IPv4 and IPv6. Xray has two loopback listeners and TCP 443 wildcard listener. UFW also permits TCP 80 and 22.
- Docker 29.9.3 (owner-reported). All three running containers share an application bridge, report Privileged=false, ReadonlyRootfs=false, CapAdd=null. Application specifies `no-new-privileges:true` and publishes a loopback-only port; PostgreSQL and Redis have no host port mappings and report SecurityOpt=null. `iptables -S DOCKER-USER` reports only chain declaration.
- File modes: historical standalone Xray config 0640 root:xray; generated Xray config 0600 root:root; panel database 0600 root:root; two WireGuard key files 0600 root:root; application .env 0600 root:root; Compose manifest 0644 root:root.
- Fail2ban policy (maxretry / findtime seconds / bantime seconds): sshd 5 / 600 / 600; 3x-ipl 1 / 32 / 1800.

These observations do not establish actual external reachability, runtime enforcement, group membership, secret contents, or WireGuard handshake success.
