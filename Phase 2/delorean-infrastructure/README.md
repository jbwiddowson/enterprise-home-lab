# Project Delorean — Phase 2: Storage Infrastructure & Disaster Recovery Preparation

**December 24, 2026 | Personal cybersecurity laboratory**

Phase 2 expanded the existing hardened Ubuntu host with independent encrypted configuration backups, physical disk health monitoring, dedicated VM storage, and post-reboot regression validation. The objective was to prepare a reliable, recoverable foundation for future enterprise-style virtualization without replacing the Phase 1 operating system.

## Results at a glance

| Measure | Observed result |
|---|---|
| Physical disk | 1 TB nominal SATA HDD; 931.5 GiB reported by Linux |
| LVM capacity | ~929.5 GiB volume group |
| VM storage | 400 GiB logical volume; ext4; mounted at `/srv/delorean/vms` |
| Free LVM capacity | ~429.5 GiB |
| Filesystem availability | 393 GiB displayed size; 373 GiB available at validation |
| Boot persistence | Successful unmount/remount from fstab and post-reboot operational check |
| Mount protections | `nodev,nosuid` verified |
| Disk health | SMART overall PASSED; short self-test completed without error |
| Aging media | 55,828 power-on hours; 1 reallocated sector; timeout attribute nonzero |
| Encrypted backups | Two dated AES-256 GPG archives copied to Windows (approximately 267 MiB together) |
| Integrity | SHA-256 matches on Linux and Windows for both copies |
| Recovery validation | Updated archive decrypted and listed successfully; no full restoration performed |
| Regression checks | SSH, Auditd, SMART monitoring and UFW active; zero failed systemd units |
| Virtualization readiness | Intel VT-x, /dev/kvm, kvm and kvm_intel present; no hypervisor deployment yet |

## Architecture

```mermaid
flowchart TB
  W["Trusted Windows workstation"] <-->|"SSH / SCP"| H["Hardened Ubuntu host"]
  H --> A["Auditd / AIDE / UFW / SSH"]
  H --> S["SMART monitoring"]
  H --> D["1 TB physical disk"]
  D --> B["Boot partition: 2 GiB"]
  D --> P["LVM PV / ubuntu-vg: ~929.5 GiB"]
  P --> R["Root LV: 100 GiB"]
  P --> V["VM LV: 400 GiB — ext4"]
  P --> F["Free capacity: ~429.5 GiB"]
  V --> M["/srv/delorean/vms"]
  M -. future .-> K["KVM / QEMU / Libvirt guests"]
  H --> E["GPG encrypted archives + SHA-256"]
  E -->|SCP| W
  W -. future offline copy .-> U["Separate removable media"]
```

Logical diagram, not a physical wiring map. The two hosts share the same site; the workstation copy is off-host, not offsite. All LVs remain on one physical disk.

## Documentation

- [Phase 2 build overview](docs/phase-02-storage/README.md)

- [01 — Storage inventory and architecture choices](docs/phase-02-storage/01-storage-inventory.md)
- [02 — Encrypted backups and cross-platform verification](docs/phase-02-storage/02-backup-recovery.md)
- [03 — Physical disk health and SMART monitoring](docs/phase-02-storage/03-smart-monitoring.md)
- [04 — LVM provisioning and persistent mounting](docs/phase-02-storage/04-storage-provisioning.md)
- [05 — Validation and troubleshooting](docs/phase-02-storage/05-validation.md)
- [06 — Operations, rollback and risk register](docs/phase-02-storage/06-operations-and-risks.md)
- [07 — Virtualization readiness and next phase](docs/phase-02-storage/07-virtualization-readiness.md)
- [Evidence index and screenshot placeholders](evidence/phase-02/README.md)
- [Sanitized configuration example](configs/phase-02-examples/README.md)

## Evidence standard

**Observed** means a screenshot visible in the project conversation showed the stated result. **Operator-reported** means the user confirmed a step or proceeded in sequence without a separately retained output. **Planned / unverified** means no sufficient execution evidence was available. This retrospective was compiled from the project conversation, not from a direct connection to the server.

Implementation is complete for the demonstrated Phase 2 scope. Disaster recovery readiness is partial: checksum validation and archive readability are not equivalent to restoring a bootable system. No claim of compliance, guaranteed reliability, or protection against every failure is made.

No raw evidence, actual backups, credentials, logs, hardware identifiers, network addresses or screenshots are included. Add reviewed sanitized evidence separately.

## Skills demonstrated

- Linux storage administration and LVM
- Filesystem provisioning, persistent mounting and mount hardening
- GPG encryption and cross-platform backup integrity verification
- Physical disk health assessment and automated SMART monitoring
- Configuration troubleshooting, validation and regression testing
- Disaster recovery planning and technical documentation

## Next phase

Phase 3 — KVM/QEMU virtualization deployment. Hardware support has been verified, but no guest virtual machines have been deployed yet.

## Evidence and repository usage

This is the standalone Phase 2 repository README. Phase 1 may remain in a separate repository or documentation directory. Add sanitized PNG screenshots only under [the Phase 2 evidence index](evidence/phase-02/README.md). Do not commit recovery archives, original logs, credentials or unreviewed screenshots.
