# Evidence index — screenshot placeholders

Add only manually reviewed, flattened, sanitized PNGs. These are **placeholders**, not fabricated screenshots. No actual image is bundled. The source cues below refer to screenshots or operator reports in the project conversation, not public file IDs or private storage paths.

| ID | Proposed filename | Capture / source cue | Publication notes |
|---|---|---|---|
| E01 | 01-hardware.png | CPU, RAM, df and load inventory | Crop usernames, host IDs, unnecessary details |
| E02 | 02-storage.png | lsblk / pvs / vgs / lvs initial storage | Remove UUIDs, serials, device unique IDs |
| E03 | 03-os-software.png | OS release, kernel, service inventory | Hide personal prompt |
| E04 | 04-network-inventory.png | Initial network inventory; previously redacted copy exists | Remove public/private addresses, MACs and gateway; keep port names if useful |
| E05 | 05-ssh-hardening.png | Effective post-change authentication settings | Recapture output if not retained; no key generation, fingerprints, or key images |
| E06 | 06-firewall.png | Active UFW policy | Recapture if necessary; remove real subnet/address |
| E07 | 07-network-failure.png | Network-online timeout and disconnected interface | Crop identifying details |
| E08 | 08-network-recovery.png | Successful exit and startup timing after reboot | Show timing and success status |
| E09 | 09-auditd-validation.png | Persistent rules, audit status and example events | Remove user-specific paths and addresses; recapture full create/delete event pair if desired |
| E10 | 10-aide-initialization.png | AIDE database files and restrictive modes | Hide any identifying path/data |
| E11 | 11-aide-test-detection.png | Test file detected, first scan summary | Remove disk/LVM identifiers and personal paths |
| E12 | 12-kernel-maintenance.png | APT history showing old kernel removal | Crop unrelated activities |
| E13 | 13-removal-groups.png | Counts grouped by directory; 40,890 removals | Redact unique device identifiers |
| E14 | 14-aide-reporting.png | Automated local report after SMTP remediation | Remove message IDs, hostnames, mail headers, full report hash if desired |
| E15 | 15-baseline-integrity.png | Matching archived and active database hashes | Crop usernames; hashes can be shown if needed, but omit raw database |
| E16 | 16-cache-growth.png | Repeated blocks / cache size before patch | Redact identifiers; preferably crop to size and repetition count |
| E17 | 17-shell-reproduction.png | EUID empty under sh and id -u = 0 | Recapture if original not retained |
| E18 | 18-patch-diff.png | Exact one-line diff and backup verification | Remove personalized prompt |
| E19 | 19-patch-validation.png | 846-byte cache after repeated build | Prefer paired before/after screenshots; no cache content |
| E20 | 20-lynis-initial.png | Initial 65 index / 45 suggestions / zero warnings | Recapture only from archived report if no screenshot; don't recreate an audit image |
| E21 | 21-patching-validation.png | Updated kernel, zero failed units, no outstanding updates at checkpoint | Remove prompt identifiers |
| E22 | 22-lynis-final.png | Final 67 index and residual SMTP warning | Retain warning; redact personal prompt |

## Suggested placement in Markdown

After verified PNGs are available, add the following relative Markdown references at the relevant sections. Until then keep them commented to avoid broken image links.

<!-- E08: ![Network initialization succeeds after Netplan change](08-network-recovery.png) -->
<!-- E09: ![Auditd persistent rules and status](09-auditd-validation.png) -->
<!-- E11: ![AIDE detects the deliberate test file](11-aide-test-detection.png) -->
<!-- E13: ![File removals grouped during investigation](13-removal-groups.png) -->
<!-- E14: ![Local automated integrity report](14-aide-reporting.png) -->
<!-- E18: ![One-line shell portability correction](18-patch-diff.png) -->
<!-- E19: ![Cache remains stable after repeated generation](19-patch-validation.png) -->
<!-- E22: ![Final Lynis assessment](22-lynis-final.png) -->

## Before committing

- [ ] Evidence actually supports its caption.
- [ ] No raw IP addresses, MACs, serial numbers, UUIDs, credentials, host fingerprints, private paths, or mailbox headers visible.
- [ ] Redactions are opaque, flattened and checked at high zoom.
- [ ] Image metadata reviewed and unnecessary EXIF removed.
- [ ] No original screenshots, logs or databases in Git staging or history.
- [ ] Outstanding findings and limitations still visible in documentation.

The repository intentionally ignores evidence images by default. After manually reviewing a specific PNG, explicitly stage that single file (for example, git add -f evidence/08-network-recovery.png). Do not force-add the entire evidence directory.
