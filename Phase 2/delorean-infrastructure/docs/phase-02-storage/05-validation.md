# 05 — Validation and troubleshooting

## Results matrix

| Test | Expected outcome | Actual evidence | Classification |
|---|---|---|---|
| Initial storage inventory | VG and root capacity known | Single PV, 100 GiB root, ~829.5 GiB free | Observed |
| LVM metadata backup | Success message | ubuntu-vg successfully backed up, initial and final | Observed |
| GPG archive creation | Both pipeline codes 0 | Initial attempt failed; successful retry 0 0; updated archive 0 0 | Observed |
| Linux checksum | OK | Both dated recovery points OK | Observed |
| Updated archive decrypt/list | GPG and tar both exit 0 | AES256.CFB output, 0 0 | Observed |
| Independent Windows copy | Local digest matches server digest | Both archives exact match | Observed |
| SMART health | Overall pass | PASSED | Observed |
| SMART short test | Completes without error | Completed without error; 0% remaining | Observed |
| SMART daemon | Enabled, active, device detected | All observed | Observed |
| VM LV | 400 GiB plus unchanged root | 400 GiB VM, 100 GiB root | Observed |
| ext4 filesystem | New filesystem on correct device | Signature absent before creation; ext4 afterward | Observed |
| fstab validation | 0 errors | Initially 1 error, then 0; 1 existing swap warning | Observed |
| Manual remount from fstab | Correct mount with security flags | rw,nosuid,nodev,relatime | Observed |
| Reboot | Mount returns after restart | User proceeded with reboot sequence; later storage output shows correct mount; no separate boot timestamp captured | Operator-reported sequence plus observed state |
| SSH | Active after restart | active, connected SSH session | Observed state |
| Auditd | Active | active | Observed state |
| smartmontools | Active | active | Observed state |
| Firewall | Active | UFW status active | Observed state; full rule set not re-audited |
| Failed systemd units | None | 0 loaded units listed | Observed |
| Directory ownership/mode | root:root 755 | Change instructed; separate stat result absent | Unverified |
| AIDE full regression | Review reports, authorize baseline changes | Not performed in this phase's captured checks | Pending |
| Full recovery exercise | Restore on separate isolated target and verify boot/workloads | Not performed | Pending |
| Extended SMART test / notification | Complete test and confirm notification delivery | Not performed | Pending |

Services active is not equivalent to testing every control. No audit event replay, AIDE baseline acceptance, effective SSH policy review or full security audit was demonstrated in Phase 2. Phase 1's residual issues remain open.

## Case A — GPG timeout and broken pipe

Initial encryption attempt returned an agent timeout, passphrase-operation cancellation and tar broken pipe. The producer could not complete after the consumer exited. Retrying the pipeline successfully yielded 0 0 and a 134 MiB displayed archive. SHA-256 validation later returned OK. The exact reason for pinentry timing out was not independently diagnosed.

Lesson: running two commands connected by a pipe requires evaluating both statuses; an archive's mere existence is not sufficient. Set GPG_TTY, refresh sudo authorization before the pipeline, enter the passphrase interactively, check both exit statuses immediately, and independently validate the finished archive.

## Case B — Wrong shell / wrong host

The operator initially attempted SCP from the Ubuntu SSH session, where the Windows-held private SSH key was not available. The server denied authentication using public key. A sudo SCP attempt also established a new known-host entry in the server-side context but authentication was denied. No SSH controls were weakened.

The operator then switched to Windows CMD. PowerShell syntax ($HOME and Get-ChildItem) was not recognized as expected; a literal $HOME directory was created. SCP itself completed successfully after replacing the server IP placeholder with the actual address. The backup files were subsequently moved to the intended Windows user-profile directory and both files were verified there.

```cmd
move "$HOME\Delorean-Backups" "%USERPROFILE%\"
dir "%USERPROFILE%\Delorean-Backups"
```

Lesson: understand trust boundaries, shell environment and variable syntax. Use %USERPROFILE% and dir in CMD; $HOME and Get-ChildItem in PowerShell; $HOME and ls in Bash. A failed authentication is evidence of denial, not general proof of security. Do not approve unknown SSH fingerprints without independent verification.

## Case C — fstab UUID placeholder

The first findmnt validation identified an unreachable boot-required source: the literal token YOUR_UUID had been copied into the fstab entry. The reboot was deferred. The operator obtained the real filesystem UUID with blkid, replaced only the placeholder, reloaded systemd and revalidated. Final check showed zero errors and one pre-existing swap-file warning.

A manual unmount/remount using only the mount point then succeeded; this was stronger evidence than syntax validation alone. The following operational checks showed the expected mount and existing services active after the requested reboot.

```bash
findmnt /srv/delorean/vms
df -hT /srv/delorean/vms
sudo lvs
systemctl is-active ssh auditd smartmontools
sudo ufw status
systemctl --failed
```

Lesson: treat startup configuration changes as controlled changes; retain a fallback, validate before restart, and verify after the change. The swap warning was not modified; confirm active swap separately if desired with swapon --show.

Evidence: [P2-13a, P2-13b, P2-14 and P2-20](../../evidence/phase-02/README.md).
