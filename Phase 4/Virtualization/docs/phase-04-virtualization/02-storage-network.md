# 02 — Storage and isolated networking

## Dedicated storage

Observed ext4 persistent mount at /srv/delorean/vms, root:root mode 0755, nosuid,nodev; lost+found retained. No reformat or global permission weakening. Initial usable free space reported by df was ~373 GiB versus pool capacity 392.65 GiB; ext4 reserved blocks are a plausible contributor, not independently confirmed.

```bash
findmnt /srv/delorean/vms
df -h /srv/delorean/vms
sudo virsh -c qemu:///system pool-define-as delorean-vms dir --target /srv/delorean/vms
sudo virsh -c qemu:///system pool-start delorean-vms
sudo virsh -c qemu:///system pool-autostart delorean-vms
sudo virsh -c qemu:///system pool-info delorean-vms
sudo virsh -c qemu:///system pool-dumpxml delorean-vms
```

Pool active, persistent and autostart enabled. Verify the mounted filesystem before creating or starting any guests, especially after host reboot. A missing mount could cause data to be written onto the root filesystem.

## Network design

| Network | Function | Configuration |
|---|---|---|
| default / virbr0 | Existing libvirt NAT | Active, autostart; not attached to the two guests |
| delorean-lab / virbr1 | Isolated internal segment | Active, persistent, autostart; no forward element |
| Physical LAN | Host management | Not directly bridged into the isolated guest network |

The private RFC1918 range itself does not enforce isolation. The libvirt bridge and forwarding rules do. Use a non-overlapping subnet; the actual laboratory subnet is omitted from public-facing configuration examples where not essential.

Preflight:
```bash
sudo virsh net-dumpxml default
ip -br addr
ip route show table all
sysctl net.ipv4.ip_forward net.ipv6.conf.all.forwarding
sudo nft list tables
sudo iptables -S FORWARD
```

The configuration used a DHCP range within an isolated /24, a host bridge address and no forward element. See the [sanitized example](../../config/delorean-lab.example.xml). Save a reviewed copy before defining.

```bash
sudo virsh net-define delorean-lab.xml
sudo virsh net-start delorean-lab
sudo virsh net-autostart delorean-lab
sudo virsh net-list --all
sudo virsh net-dumpxml delorean-lab
ip -br addr show virbr1
sudo iptables -S LIBVIRT_FWI
sudo iptables -S LIBVIRT_FWO
sudo iptables -S LIBVIRT_FWX
sudo iptables -S LIBVIRT_INP
```

Observed forwarding rejection rules for virbr1, internal bridge communication allowance, and DHCP/DNS INPUT allowances. IPv4 forwarding globally enabled by the virtualization stack; IPv6 forwarding disabled. Libvirt rules can precede UFW rules, so UFW active alone is not proof of isolation. The host is intentionally reachable for selected services.

[Storage PreConfiguration](../../evidence/phase-04/04-05-storage-preconfiguration.PNG)
[Storage Validation](../../evidence/phase-04/04-06-storage_pool_validation.PNG)
[Network Preconfiguration](../../evidence/phase-04/04-07_network_preconfiguration.PNG)
[Network Isolation](../../evidence/phase-04/04-08_network_isolation_validation.PNG)
[Firewall Isolation](../../evidence/phase-04/04-09_firewall_isolation_validation.PNG)
[Network Security](../../evidence/phase-04/04-10-host-network-security-validation.PNG)

[Firewall Counter](../../evidence/phase-04/04-21_firewall_counter_validation.PNG)
[Infrastructure Validation](../../evidence/phase-04/04-22_vm_infrastructure_validation.PNG)
[Host Service Exposure](../../evidence/phase-04/04-23_host_service_exposure_validation.PNG)
[Host Listening Port](../../evidence/phase-04/04-24_host_listening_port_inventory.PNG)

[Firewall Validation](../../evidence/phase-04/04-28_udp_ipv6_firewall_validation.PNG)