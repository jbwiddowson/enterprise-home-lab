# 01 — Storage inventory and architecture choices

## Initial state

| Item | Value | Evidence |
|---|---|---|
| Host | Existing Ubuntu Linux server | Observed terminal and previous phase |
| CPU | 16 logical CPUs, 8 physical cores (2 sockets × 4 cores × 2 threads) | Earlier hardware inventory |
| Memory | Approximately 50 GiB | Earlier hardware inventory |
| Physical disk | /dev/sda, 931.5 GiB | Observed |
| Boot partition | /dev/sda2, ext4, 2 GiB | Observed |
| LVM physical volume | /dev/sda3, ~929.5 GiB | Observed |
| Volume group | ubuntu-vg, single PV | Observed |
| Root LV | ubuntu-lv, 100 GiB, ext4 | Observed |
| Initial free VG capacity | ~829.5 GiB | Observed |
| Initial root usage | ~12 GiB used, ~82 GiB available, 13% | Observed |
| Swap | /swap.img, file based | Observed fstab entry; activation not independently rechecked |

```bash
lsblk -o NAME,TYPE,SIZE,FSTYPE,MOUNTPOINTS
sudo vgs
sudo lvs
df -hT
cat /etc/fstab
sudo du -sh /etc /var/lib/aide /var/log/delorean-audits /var/log/audit
```

The initial backup source sizes were approximately 7.7 MiB (/etc), 89 MiB (AIDE), 48 MiB (Delorean audit artifacts), and 972 KiB (Auditd). These were point-in-time measurements, not a prediction of archive size.

## Decision: retain Ubuntu

The original roadmap involved Proxmox. Phase 2 instead prepared the existing hardened Ubuntu host for KVM/QEMU/Libvirt. This avoids replacing the OS and repeating Phase 1 host hardening. The deployment remains a future phase. No Proxmox installation, VM, bridge, VLAN or guest OS is represented as completed.

## Storage allocation

| Purpose | Initial | Final |
|---|---:|---:|
| Root OS LV | 100 GiB | 100 GiB |
| Dedicated VM LV | 0 | 400 GiB |
| Unallocated VG capacity | ~829.5 GiB | ~429.5 GiB |

Future AI, project, monitoring and automation storage allocations were discussed but deliberately deferred. Free extents provide flexibility while actual workloads are measured. No RAID or redundancy was added.

An LVM VG is a pool of allocatable physical extents; an LV is a block device that can be formatted and mounted. Logical separation can limit workload space consumption but does not provide independent physical fault domains. The ext4 filesystem reports less than nominal LV capacity due to filesystem metadata and reserved blocks. These are normal allocation distinctions rather than evidence of lost physical storage.


[Storage](../../evidence/phase-02/01-storage-inventory.png.PNG).
[Logical Volume Creation](../../evidence/phase-02/11-logical-volume-creation.PNG).
[VM File Creation](../../evidence/phase-02/12-vm-filesystem-creation.PNG).
[Mount Persistence Test](../../evidence/phase-02/14-mount-persistence-test.PNG).
[Storage and Security Validation](../../evidence/phase-02/20-storage-and-security-validation.PNG).