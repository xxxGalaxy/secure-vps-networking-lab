#!/usr/bin/env python3
"""Read-only local inventory. Review results before sharing."""
import ipaddress
import re
import subprocess


def run(*args):
    try:
        result = subprocess.run(args, capture_output=True, text=True, timeout=10)
        return result.returncode, result.stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        return -1, ""


def scope(address):
    address = address.strip("[]").split("%", 1)[0]
    if address in ("*", "0.0.0.0", "::"):
        return "wildcard"
    try:
        ip = ipaddress.ip_address(address)
        if ip.is_loopback:
            return "loopback"
        if ip.is_link_local:
            return "link-local"
        return "specific-address"
    except ValueError:
        return "unknown"


print("=== Relevant service states ===")
for service in ("x-ui", "3x-ui", "xray", "docker", "fail2ban", "ufw", "nftables", "xray-access-archive"):
    _, state = run("systemctl", "is-active", service)
    print(service, state if state else "unknown")

print("=== Listening sockets (addresses omitted) ===")
rc, sockets = run("ss", "-H", "-lntup")
if rc == 0:
    for line in sockets.splitlines():
        parts = line.split(maxsplit=6)
        if len(parts) < 6 or ":" not in parts[4]:
            continue
        address, port = parts[4].rsplit(":", 1)
        names = re.findall(r'\("([^"\n]+)"', parts[6]) if len(parts) > 6 else []
        print(parts[0], port, scope(address), ",".join(sorted(set(names))) or "unknown")
else:
    print("socket inventory unavailable")

print("=== WireGuard ===")
rc, interfaces = run("wg", "show", "interfaces")
print("host interface count:", len(interfaces.split()) if rc == 0 else "unknown")
rc, links = run("ip", "-o", "link", "show", "type", "wireguard")
print("kernel link count:", len(links.splitlines()) if rc == 0 else "unknown")

print("=== Docker published ports (addresses omitted) ===")
rc, ports = run("docker", "ps", "--format", "{{.Ports}}")
if rc == 0:
    for index, line in enumerate(ports.splitlines(), 1):
        mappings = re.findall(r':(\d+)->(\d+(?:-\d+)?)/(tcp|udp)', line)
        print("container", index, "published mappings:", mappings)
else:
    print("Docker inventory unavailable")
