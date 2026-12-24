# Phase 2 — Evidence index and screenshot placeholders

No raw screenshots or real recovery archives are bundled. The following filenames are suggested destinations for **sanitized PNG copies**. Numbering follows the conversation, including the later combined screenshot named “20 storage and security validation” and the final 21–23 series. Gaps are intentional; do not fabricate missing evidence. If a saved filename differs, rename the sanitized copy or update the link to match it.

| ID | Proposed filename | Capture / source cue | Evidence status |
|---|---|---|---|
| P2-01 | 01-storage-inventory.png | lsblk, vgs, lvs; ~829.5 GiB initially free | Observed |
| P2-02 | 02-encrypted-backup.png | Initial successful tar/GPG 0 0, 134 MiB; earlier timeout may also be visible | Observed |
| P2-03 | 03-backup-integrity.png | Initial SHA-256 check OK | Observed |
| P2-04 | 04-backup-recovery-validation.png | Initial decryption/listing, if separately captured; 0 0 | Not separately evidenced; optional, do not fabricate |
| P2-05 | 05-offsite-backup-transfer.png | Initial SCP transfers 100%; shell error may be cropped | Observed; filename legacy, transfer is off-host not offsite |
| P2-06 | 06-windows-backup-integrity.png | Initial certutil and original digest match | Observed |
| P2-07 | 07-physical-disk-health.png | SMART PASSED, 55,828 hours, one reallocated sector, 32 °C | Observed |
| P2-08 | 08-smart-self-test.png | Short self-test completed without error | Observed |
| P2-09 | 09-automated-disk-monitoring.png | smartmontools enabled/active; one device monitored; config | Observed |
| P2-10 | 10-hardware-virtualization-support.png | VT-x, /dev/kvm; module output may be separate | Observed |
| P2-11 | 11-logical-volume-creation.png | lvcreate and vgs/lvs; 400 GiB VM LV, 429.5 GiB free | Observed |
| P2-12 | 12-vm-filesystem-creation.png | wipefs -n, mkfs.ext4 and lsblk; correct volume | Observed |
| P2-13a | 13a-fstab-validation-error.png | First validation, literal UUID placeholder, one error | Observed; optional troubleshooting |
| P2-13b | 13b-fstab-validation-success.png | Correct UUID resolves, zero errors, one swap warning | Observed |
| P2-14 | 14-mount-persistence-test.png | Unmount/remount, ext4 and rw,nosuid,nodev,relatime | Observed |
| P2-20 | 20-storage-and-security-validation.png | Combined final screenshot: mounted VM storage, LV size, active services/UFW, 0 failed units | Observed state after requested reboot; no boot timestamp |
| P2-21 | 21-phase2-encrypted-backup.png | Updated archive creation and 0 0 exit codes | Observed |
| P2-22 | 22-phase2-backup-validation.png | Updated checksum OK, AES256.CFB, decrypt/list 0 0, 134 MiB and mode 600 | Observed |
| P2-23 | 23-phase2-windows-integrity.png | Four files, updated SCP and matching Windows/server SHA-256 | Observed |

The earlier separate 15 and 16 post-reboot placeholders are consolidated into P2-20. 17–19 were not assigned in the available conversation. Do not renumber the rest just to fill gaps. Additional useful private screenshots include source size measurement, GPG availability, successful vgcfgbackup, kernel modules, and the Windows folder relocation; these are optional and may be documented without a public screenshot.

## Add images

Copy reviewed PNGs into this folder. Remove the HTML comment markers around each matching line below only when the filename exists. Multiple images can be included with separate Markdown image references. The captions intentionally distinguish actual results from future testing.

<!-- ![Initial storage inventory](01-storage-inventory.png) -->
<!-- ![Initial encrypted archive creation](02-encrypted-backup.png) -->
<!-- ![Initial Linux checksum verification](03-backup-integrity.png) -->
<!-- ![Initial archive readability, only if a real capture exists](04-backup-recovery-validation.png) -->
<!-- ![Off-host SCP transfer](05-offsite-backup-transfer.png) -->
<!-- ![Initial Windows checksum comparison](06-windows-backup-integrity.png) -->
<!-- ![Physical disk SMART health and risk indicators](07-physical-disk-health.png) -->
<!-- ![SMART short self-test complete](08-smart-self-test.png) -->
<!-- ![Automated SMART monitoring service](09-automated-disk-monitoring.png) -->
<!-- ![Hardware virtualization readiness](10-hardware-virtualization-support.png) -->
<!-- ![VM logical volume creation](11-logical-volume-creation.png) -->
<!-- ![New ext4 filesystem](12-vm-filesystem-creation.png) -->
<!-- ![Initial fstab validation error](13a-fstab-validation-error.png) -->
<!-- ![Corrected fstab validation](13b-fstab-validation-success.png) -->
<!-- ![Persistent remount and hardening options](14-mount-persistence-test.png) -->
<!-- ![Final combined storage and security checks](20-storage-and-security-validation.png) -->
<!-- ![Phase 2 encrypted backup creation](21-phase2-encrypted-backup.png) -->
<!-- ![Phase 2 backup readability and checksum](22-phase2-backup-validation.png) -->
<!-- ![Phase 2 Windows checksum verification](23-phase2-windows-integrity.png) -->

## Publication review checklist

- [ ] Keep originals outside Git. Export a separate flattened PNG copy.
- [ ] Permanently obscure actual IPs, network addresses, usernames, identifying hostnames, private paths, disk serial/WWN, filesystem UUIDs, volume serial, SSH key paths/fingerprints, secrets and recovery passphrases. Preserve only project-safe names and required evidence.
- [ ] Consider masking full backup digests except matching short prefixes/suffixes if you want to show comparison; keep original full digests private for verification. Do not include backup bytes.
- [ ] Crop unrelated shell history; review at high zoom and remove unnecessary metadata.
- [ ] Preserve important warnings, error codes, and scope qualifiers rather than hiding unfavorable findings.
- [ ] Check staged changes and Git history for originals or sensitive artifacts. Deleting a tracked secret later does not remove it from history.
- [ ] If evidence is missing, leave the placeholder commented. Never simulate an actual terminal screenshot.

The integration instructions include ignore rules for Phase 2 evidence. Explicitly stage only reviewed images, not the entire evidence directory. Example from repository root: `git add -f evidence/phase-02/20-storage-and-security-validation.png` (only if the file exists).
