# Validation plan

All activities are restricted to infrastructure owned or explicitly administered by the project owner. The status below distinguishes observed configuration from test outcomes.

| Check | Status | Evidence or next action |
| --- | --- | --- |
| Service and socket inventory | Observed | x-ui and Xray runtime processes, local listeners, standalone service inactive |
| Effective SSH authentication policy | Observed | sshd -T summary; external login behavior not tested |
| Docker published ports | Observed | Application loopback mapping; no database/cache host mappings |
| Firewall defaults | Observed | UFW status; effective packet handling untested |
| Fail2ban jail counters | Observed | Both jail counters supplied; filters and actions not validated |
| Generated REALITY settings | Observed (configuration only) | Owner-provided protocol summary includes VLESS with REALITY; loaded runtime settings unverified |
| WireGuard runtime | Partial | Generated Xray configuration contains a WireGuard outbound; no host kernel link observed. Verify peer connectivity and authorized traffic separately; no test result claimed. |
| Management interface access | Pending | Identify listeners and verify intended authentication and reachability from an authorized client |
| External ingress validation | Pending | Owner-controlled test against the owner's VPS, limited to expected service reachability |
| Archive policy | Pending | Review retention, access permissions and coverage without publishing raw logs |
| Original source | Recovered | Owner-supplied historical source archived; Bash syntax check passed; execution not tested |
| Historical source security review | Static review | Findings and proposed mitigations documented; no remediation or exploit testing claimed |

Record date, environment, expected behavior, observed result, and limitations for each completed test. Do not label an inventory as a penetration test or infer results from configuration alone.

## Completed baseline checks

See [baseline audit](baseline-audit.md) for ST-001 through ST-005. External reachability, WireGuard traffic, and remediation/regression checks remain pending.
