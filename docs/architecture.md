# Architecture inventory

```mermaid
flowchart TD
  H[Debian 12 VPS] --> F[UFW: active]
  H --> B[Fail2ban: sshd and 3x-ipl]
  H --> S[SSH: key authentication]
  H --> UI[3x-ui: active]
  UI --> X[Xray runtime: TCP 443 listener]
  X --> I[Loopback listeners]
  H --> D[Docker: active]
  D --> A[Application: loopback-published port]
  D --> P[PostgreSQL: no host mapping]
  D --> R[Redis: no host mapping]
  H --> L[Xray access archive: active]
  H -.-> W[Host WireGuard tools and key files: no kernel link observed]
  UI -.-> C[Generated configuration: tunnel and VLESS REALITY inbounds]
  C -.-> O1[Configured freedom and blackhole outbounds]
  C -.-> O2[Configured WireGuard outbound]
  C -.-> O3[Configured VLESS outbound]
  H -.-> O[Historical standalone Xray config: VLESS and REALITY]
```

The owner confirms migration from standalone Xray to 3x-ui. Process and service observations support that architecture. The diagram is a component inventory, not a verified traffic flow; dashed edges represent configuration metadata rather than tested connections. The owner inspected the 3x-ui generated configuration at `/usr/local/x-ui/bin/config.json`; whether this exact file is loaded by the running process has not been independently checked. A configured Xray WireGuard outbound is consistent with a userspace implementation and no visible host kernel link. Actual peer connectivity, routing and traffic remain unverified. Two x-ui listeners bind wildcard addresses and have corresponding firewall allowances; internet reachability and their exact functions are untested. Docker mappings are observed locally, not proof of external isolation.
