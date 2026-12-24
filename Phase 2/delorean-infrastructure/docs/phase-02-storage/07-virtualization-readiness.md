# 07 — Virtualization readiness and next phase

## Observed capability

```bash
lscpu | grep -i virtualization
ls -l /dev/kvm
lsmod | grep kvm
groups
```

| Check | Result |
|---|---|
| CPU virtualization | Intel VT-x |
| KVM device | /dev/kvm present, character device, root:kvm |
| Kernel modules | kvm_intel and kvm loaded; irqbypass visible |
| Operator groups | No kvm or libvirt membership in observed group list |
| Capacity | 16 logical CPUs, ~50 GiB RAM, dedicated 400 GiB ext4 VM volume |
| Hypervisor userspace | Not established in this phase |
| Guest OS deployment | Not performed |

No user/group modification was needed at this stage. VT-x and kernel support do not guarantee compatibility with every guest; validate instruction-set features and current guest requirements, including Windows 11 restrictions and security-platform resource demands. Older CPUs and the shared spinning drive may limit concurrency and throughput. No assumption of nested virtualization or IOMMU support is made.

## Phase 3 work plan (proposed)

1. Review Ubuntu-supported KVM/QEMU/Libvirt packages and versions, and capture planned dependencies before installation.
2. Install and validate the hypervisor with supported tooling; review newly exposed sockets/ports and service privileges.
3. Define a dedicated storage pool within /srv/delorean/vms, ensuring the mount is genuinely present. Set least-privilege ownership and verify confinement.
4. Design isolated virtual networking before running test workloads. Avoid bridging attack lab traffic into the trusted home LAN. Apply deny-by-default boundaries and review interaction with existing UFW.
5. Deploy one lightweight guest first, validate boot, networking, storage and resource use; then expand sequentially.
6. Document guest installation media provenance, license/requirements, VM snapshots vs independent backups, and restore testing.
7. Recheck Phase 1 controls and AIDE changes after the hypervisor installation. Do not automatically accept a new baseline.

Future guests include Windows Server, Windows clients, Ubuntu, Kali, pfSense, Splunk and Security Onion. This list describes planned capabilities, not installed systems. Some platforms may require different allocations or newer hardware.

## Build roadmap (updated)

| Phase | Scope | Status |
|---|---|---|
| 01 | Linux hardening and security monitoring | Complete with residual risks |
| 02 | Storage infrastructure and disaster recovery preparation | Implementation complete; restore test pending |
| 03 | KVM/QEMU virtualization deployment | Planned |
| 04 | Virtual networking and segmentation | Planned |
| 05 | Active Directory | Planned |
| 06 | DNS and DHCP | Planned |
| 07 | Firewall security | Planned |
| 08 | Centralized security monitoring | Planned |
| 09 | Endpoint security | Planned |
| 10 | Authorized attack simulation in isolated lab | Planned |
| 11 | Incident response | Planned |
| 12 | Vulnerability management | Planned |
| 13 | AI-assisted security automation | Planned |

AI-assisted investigation remains a future read-only, human-reviewed workflow. No AI agent or automated remediation was deployed in this phase.

Evidence: [P2-10 and P2-20](../../evidence/phase-02/README.md).
