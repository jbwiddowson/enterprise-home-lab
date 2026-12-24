# 01 — Infrastructure and initial discovery

## Objective and business context

Establish an asset inventory and normal operating baseline before modifying a host. In a business, this supports vulnerability management, capacity planning, incident triage, change control, and service availability.

## Hardware and software inventory

| Asset | Observed specification |
|---|---|
| Platform | Physical server, project name Delorean |
| CPU | Two Intel Xeon E5530 processors, 8 physical cores, 16 logical processors, 2.40 GHz nominal |
| Virtualization | Intel VT-x reported; no guest virtualization detected by systemd-detect-virt |
| Memory | ~50 GiB recognized, ~49 GiB available during initial idle check |
| Swap | 8 GiB |
| Physical storage | ~931.5 GiB, single disk visible to OS |
| Initial root volume | 100 GiB LVM LV, ~98 GiB filesystem, ~12 GiB used |
| Initial unallocated VG space | ~829.5 GiB (rounded) |
| OS | Ubuntu 26.04 LTS, Debian family |
| Kernel | Initially 7.0.0-30-generic; 7.0.0-56-generic observed after later upgrade |
| Management | Windows SSH client; separate power-management endpoint |

Old CPU hardware lacks modern vector instruction support and reported hardware vulnerability/mitigation limitations. Do not assume modern software or isolation guarantees on this host. Firmware support and exact mitigations require separate assessment.

## Storage design

```mermaid
flowchart TD
    D[Physical disk ~931.5 GiB] --> B[Boot partitions ~2 GiB]
    D --> P[LVM physical volume]
    P --> G[Volume group ~929.5 GiB]
    G --> V[Root logical volume 100 GiB]
    G --> U[Unallocated ~829.5 GiB]
```

LVM allows logical allocation and future expansion; it does not provide redundancy or backups. No new project volumes were provisioned in this phase.

## Network inventory

The host has two Ethernet interfaces, one connected and one disconnected during assessment. The active interface used DHCP. IPv6 was enabled. The server connects through an Ethernet switch to the home router. The BMC/power-management endpoint is distinct from the operating system address; its network isolation and firmware status were not validated.

Initial listening sockets included SSH on IPv4 and IPv6 wildcard addresses, local DNS resolution, DHCP/DHCPv6, and local chrony management. Later Postfix listened on loopback only. Listening does not equal internet reachability; router and external exposure were not independently tested.

## Discovery commands (read-only unless noted)

```bash
hostname
uptime
free -h
df -h
lscpu
lsblk
sudo pvs
sudo vgs
sudo lvs
cat /etc/os-release
uname -r
dpkg -l | wc -l
apt list --upgradable
systemctl list-units --type=service --state=running --no-pager
ip -br a
ip route
sudo ss -tulnp
sudo ufw status verbose
sudo nft list ruleset
id
getent group sudo
sudo -l
timedatectl
```

The package-line count included headings and may include non-installed package records. Initial count was 737 lines, not an exact software asset count. The system initially reported around 236 processes and 20 running services. Process count alone is not a security metric.

## Initial findings

| ID | Observation | Consequence |
|---|---|---|
| DEL-001 | UFW inactive; no nftables rules displayed | Missing demonstrated host-level filtering |
| DEL-002 | SSH password authentication enabled | Password guessing exposure |
| DEL-003 | Root SSH setting prohibit-password | Direct root key login potentially allowed |
| DEL-004 | Legacy CPU hardware | Residual hardware vulnerability risk |
| DEL-005 | Unused LXD group membership and installer socket | Unneeded privilege path / functionality |
| DEL-006 | Failed SSH attempts followed by success | Requires source/context correlation; not proof of intrusion |

UTC and NTP synchronization were observed. Automatic package updates and unattended upgrades were configured for daily operation. Package scope and long-term compliance were not independently established.

E01–E04 in the 
[Hardware](../../evidence/01-hardware.png)
[Storage](../../evidence/02-storage.png)
[OperatingSystem](../../evidence/03-os-software.png)
[Network](../../evidence/04-network-inventory.png)
