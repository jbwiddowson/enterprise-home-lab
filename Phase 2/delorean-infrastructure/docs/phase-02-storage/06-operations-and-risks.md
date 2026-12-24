# 06 — Operations, rollback and risk register

## Routine operations

```bash
sudo vgs
sudo lvs
findmnt /srv/delorean/vms
df -hT /srv/delorean/vms
sudo smartctl -H -A /dev/sda
sudo smartctl -l selftest /dev/sda
systemctl is-active ssh auditd smartmontools
sudo ufw status
systemctl --failed
sudo auditctl -s
```

Review AIDE alerts and package maintenance history before approving any baseline update; Phase 2 installed a package and changed /etc and mount configuration, which can legitimately trigger detections. Do not automatically suppress all changes associated with LVM or storage. Refresh package inventories, LVM metadata and encrypted archives after approved configuration changes. Monitor both host and Windows free space and retain dated known-good recovery points.

## Rollback procedures (planned, not executed end to end)

Only use in a maintenance window with trusted console access. Preserve existing files and collect evidence before changing anything. Never paste this entire section as a script.

### fstab recovery

If a new mount fails but the system is accessible, inspect current fstab and the pre-edit backup. Confirm the backup belongs to this change and is known good. Preserve the failed configuration in restricted local storage. Restore only the previous known-good record or remove/comment the newly added entry; do not overwrite unrelated subsequent changes. If the entire saved pre-change file is appropriate, restore with sudo cp -a from the verified backup path, then run:

```bash
sudo systemctl daemon-reload
sudo findmnt --verify --verbose
```

If the host cannot boot, use local console/recovery media to access and edit the installed system's fstab, not the live rescue system's file. No emergency-boot recovery was tested.

### VM storage rollback

Stop dependent services and guests first; verify data is independently backed up and the correct filesystem is mounted. Remove the matching fstab record, reload systemd, and unmount cleanly. Do not force an unmount. The LV may be retained intact for later recovery, and unused free extents require no changes. Only if data has been preserved and deletion is explicitly approved should an administrator remove the exact new LV; lvremove destroys its contents. Never remove the root LV or PV. A new VG configuration backup records the resulting metadata. The observed deployment did not execute LV removal.

### LVM metadata recovery

vgcfgbackup saves LVM metadata (not filesystem contents or partition contents). Use metadata matching the exact storage state and device identities; retain pre- and post-change versions. vgcfgrestore is an emergency operation with significant data-loss potential if the wrong metadata is selected, particularly after allocation changes. Inspect available backups and seek expert review before restoring; no metadata restoration was tested.

### Encrypted archive recovery

1. Retrieve a known-good encrypted recovery point from independent storage and compare its SHA-256 digest using a trusted reference.
2. Use GPG in an isolated test system with access to the recovery passphrase.
3. Confirm decrypted stream and archive listing before extraction.
4. For a full exercise, use a disposable isolated target, inspect archive members and extract into a fresh controlled directory, never directly over the live system. Treat all extracted files as sensitive, including account databases, private host keys and audit evidence. Review tar metadata and handle ownership/ACLs/xattrs only in an authorized recovery environment.
5. Rebuild the OS from trusted installation media, validate compatibility and selectively restore approved secrets/configuration, LVM layout and security tool state; substitute new identities where appropriate. Reinstall packages from supported repositories rather than blindly reusing an old package list.
6. Validate boot, mounts, authentication, security rules, audit logging, AIDE, application data and permissions. Record restoration elapsed time and discrepancies. Securely retire the isolated test copy.

Do not restore the entire /etc tree wholesale onto a running or differently versioned system. Do not use a backup containing uncertain compromise without independent investigation.

### SMART package / monitoring rollback

Retain the default device configuration and logs. If an investigation requires stopping monitoring, document the maintenance window, restore it afterward and confirm the daemon detects the drive. Disabling the service would reduce detection coverage. Never mistake SMART test results for recovery data.

## Residual risk register

Qualitative priorities are proposed, not measured enterprise risk scores.

| Risk | Priority | Current control | Outstanding action |
|---|---|---|---|
| Single aging HDD, 55,828 h and one reallocated sector | High | SMART monitoring, two off-host recovery copies | Replace/upgrade media as appropriate; trend attributes, extended self-test |
| No full system or VM backup | High | Encrypted configuration and evidence backups | Test bare-metal rebuild; introduce guest backup strategy before VM workloads |
| Both machines in same location; online copies vulnerable to shared incidents | High | Off-host Windows archive | Add offline or geographically separate encrypted copy; verify retention |
| Passphrase loss or disclosure | High | Interactive GPG encryption | Secure separate passphrase recovery and test it |
| Backup and checksum both replaceable by an adversary | Medium | Independently calculated SHA-256 | Protect trusted digest separately; consider authenticated/signed manifest |
| Live data not a consistent snapshot; active audit log excluded | Medium | Limited archive scope documented | Export/rotate logs in coordinated workflow and test snapshot-based or application-consistent backup |
| fstab failure or accidental root disk use when missing VM mount | Medium | Validated required mount; console fallback | Add explicit guest-service mount dependencies and failure handling |
| SMART warnings not delivered | Medium | Daemon active and recipient configured | Test notification routing and escalation |
| Power interruption | Medium | Controlled shutdown procedure | Reliable UPS, tested shutdown automation |
| AIDE reconciliation not rerun after changes | Medium | Phase 1 baseline preserved | Review new integrity report and authorized changes before accepting any baseline |
| Future resource exhaustion / unsupported guests | Medium | 400 GiB isolated VM LV, free VG extents | Validate CPU features, guest requirements and resource limits; monitor disk I/O |
| VM-specific permission and isolation design incomplete | Medium | Mount hardening; group checks | Configure least privilege, AppArmor and isolated networking in Phase 3 |

## Recovery objectives

RPO and RTO were not measured. Manual, point-in-time configuration copies demonstrate recoverability preparation, not an agreed service-level objective. Define backup frequency, retention, maximum tolerable data loss and restoration time; measure both during an isolated recovery exercise.

## Technical references

- Ubuntu manual: [lvcreate](https://manpages.ubuntu.com/manpages/noble/man8/lvcreate.8.html)
- Ubuntu manual: [mkfs.ext4](https://manpages.ubuntu.com/manpages/noble/man8/mkfs.ext4.8.html)
- Ubuntu manual: [fstab](https://manpages.ubuntu.com/manpages/resolute/man5/fstab.5.html)
- On the host: man smartctl, man smartd.conf, man gpg, man mount, man findmnt, man vgcfgbackup, man vgcfgrestore, man tar.
