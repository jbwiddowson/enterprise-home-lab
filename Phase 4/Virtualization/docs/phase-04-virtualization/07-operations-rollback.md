# 07 — Operations and rollback

These procedures are operational guidance, not evidence of a completed rollback. Do not execute as a single script. Confirm targets, backups and a maintenance window first. Do not make management-network changes over the only available SSH session without fallback access.

## Resume after reboot

On physical host, verify hostname and virtualization detection (none). Then check:
```bash
findmnt /srv/delorean/vms
sudo virsh -c qemu:///system net-list --all
sudo virsh -c qemu:///system pool-list --all
sudo virsh -c qemu:///system list --all
```
Pool and network autostart are enabled; VM autostart is disabled. Confirm correct storage and guest attachment before startup. Start the intended domain if shut off and connect using:
```bash
sudo virsh start delorean-test01
sudo virsh console delorean-test01
```
Ctrl+] detaches from console without stopping the guest. Ctrl+C interrupts a foreground process, not a network interface. Always verify hostname and systemd-detect-virt before system-level commands.

## Preserve virtualization state before changes

Gracefully shut down guests and verify state. Export domain, pool and network XML to a protected private location. Back up QCOW2 images while guests are off using an appropriate backup process; verify checksums and independently test restores. Avoid copying live disk images as if they were consistent backups. Preserve ISO checksums and signatures.

## VM rollback

If a guest is no longer required, stop it gracefully and verify the domain. Only after exporting XML and preserving its storage, optionally undefine the intended guest, accounting for any firmware/NVRAM or other managed state; retain virtual disks by default. Never use remove-all-storage unless the operator specifically authorizes irreversible disk deletion. Restoring a guest requires its matching domain XML, disk and intended network; verify identity uniqueness and disk paths before boot.

## Network rollback

With affected guests stopped and configuration exported, disable autostart for the isolated network and stop it only if needed. The network definition can be removed separately after confirming no dependents. Do not remove default NAT or modify the physical NIC as part of this rollback. Restore using saved XML via net-define, net-start and net-autostart. Verify forwarding policy and isolation through live tests after restoration.

## Storage rollback

Stop dependent guests. Export the pool definition. Disable pool autostart and stop the pool if needed, verifying no dependent workloads. Undefining a pool removes its registration, not a request to wipe the underlying filesystem. Do not run pool-delete, format or alter /etc/fstab merely to undo registration. Re-register the existing directory after verifying the correct mount and permissions.

## AIDE rollback

Preserve the currently active candidate as a separate protected copy before restoring the original. Verify the rollback backup's checksum against the previously recorded original hash and ensure no scheduled AIDE activity is underway. Copy the backup to a temporary same-filesystem file, preserve permissions/ownership, then replace the active database atomically. If reverting the QCOW2 exclusion too, preserve the custom rule before disabling it and run a configuration check. Restoring a pre-virtualization baseline will deliberately report legitimate changes from this phase. Capture and inspect the next scan; do not interpret that as unexpected compromise without triage.

## Host security and package rollback

Do not purge virtualization packages as routine rollback: removing them can affect dependent software, network rules and stored configurations. Review package manager history and simulate any removals first; back up all domain/network/pool configuration. Preserve existing SSH, UFW, Auditd and AIDE controls. Verify management login in a separate session and review the loaded security configuration afterward.

No production service was changed for the outstanding Lynis warnings. Do not automatically apply all suggestions.
