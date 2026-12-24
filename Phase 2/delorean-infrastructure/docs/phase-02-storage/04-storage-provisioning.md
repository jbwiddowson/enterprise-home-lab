# 04 — LVM provisioning, filesystem and persistent mount

## Controlled allocation

The following commands describe a completed change, not a script to rerun indiscriminately. On a new system confirm the target VG, free extents, console fallback and backups before modifying storage. Never format the physical OS disk or existing root LV.

```bash
sudo vgs
sudo lvs
sudo lvcreate -L 400G -n vm-storage ubuntu-vg
sudo lvs
sudo vgs
```

Observed: new 400 GiB vm-storage LV; root remained 100 GiB and ~429.51 GiB free in the VG.

## Filesystem preparation

```bash
lsblk -f
sudo wipefs -n /dev/ubuntu-vg/vm-storage
```

Observed: no existing signature was printed for the new volume. Stop if the device is not demonstrably the intended empty LV.

**Destructive to contents of the target LV; never run against /dev/sda, /dev/sda3 or ubuntu-lv.**

```bash
sudo mkfs.ext4 -L vm-storage /dev/ubuntu-vg/vm-storage
lsblk -f
sudo mkdir -p /srv/delorean/vms
sudo mount /dev/ubuntu-vg/vm-storage /srv/delorean/vms
findmnt /srv/delorean/vms
df -hT /srv/delorean/vms
```

Observed ext4 creation and label. The mount was verified subsequently.

## Persistent mount configuration

The operator was instructed to back up fstab before editing; the original backup file's presence was not separately shown. Confirm the file exists before relying on it.

```bash
sudo cp -a /etc/fstab /etc/fstab.phase2.bak
sudo blkid -s UUID -o value /dev/ubuntu-vg/vm-storage
sudo nano /etc/fstab
```

Add exactly one record for the new volume. Replace the example token with the real UUID obtained from blkid; never use the literal placeholder.

```fstab
UUID=<VM_STORAGE_UUID> /srv/delorean/vms ext4 defaults,nodev,nosuid 0 2
```

| Field | Purpose |
|---|---|
| UUID | Stable filesystem identity; not the physical disk serial |
| /srv/delorean/vms | Lab-specific service data mount |
| ext4 | Filesystem |
| defaults,nodev,nosuid | Standard options plus device-file and setuid/setgid restrictions |
| 0 | No legacy dump scheduling |
| 2 | Non-root fsck ordering |

A required mount was selected (no nofail option). This avoids silently accepting missing storage but may affect startup if the volume cannot be mounted. For future guest services, use explicit mount dependencies and fail safely rather than writing VM images to the underlying root directory.

```bash
sudo findmnt --verify --verbose
sudo systemctl daemon-reload
sudo findmnt --verify --verbose
```

First verification found the literal UUID placeholder; it was corrected before restarting. Final output: 0 parse errors, 0 errors, 1 existing swap-file warning. See the [troubleshooting record](05-validation.md).

## Remount validation

Perform only while there are no active VM workloads or open files on this mount. Stop if unmount reports busy; do not force/lazily detach.

```bash
sudo umount /srv/delorean/vms
sudo mount /srv/delorean/vms
findmnt -o TARGET,SOURCE,FSTYPE,OPTIONS /srv/delorean/vms
df -hT /srv/delorean/vms
```

Observed: /dev/mapper/ubuntu--vg-vm--storage, ext4, rw,nosuid,nodev,relatime; 393 GiB reported size, 2.1 MiB used, 373 GiB available at ~1% usage.

The following ownership change was instructed, but its separate stat output was not captured. Verify before workloads are added.

```bash
sudo chown root:root /srv/delorean/vms
sudo chmod 755 /srv/delorean/vms
stat -c '%A %a %U:%G %n' /srv/delorean/vms
sudo vgcfgbackup
```

Expected root:root and 755. This permits traversal/listing but not arbitrary non-root writes. Future Libvirt image directories require deliberate service permissions, confinement and pool configuration; mode 755 on the mount alone is not guest-data isolation. Do not grant broad permissions to make a failing VM start.

LVM metadata backup was observed successfully again after the post-reboot checks. It does not contain filesystem data.

Evidence: [P2-11–14 and P2-20](../../evidence/phase-02/README.md).
