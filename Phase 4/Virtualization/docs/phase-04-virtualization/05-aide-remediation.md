# 05 — AIDE performance and baseline remediation

## Problem and root cause

During the security regression check, AIDE appeared stalled at more than 33 minutes. A second SSH session showed ~97% CPU and an open ~2.38 GB QCOW2 disk at 35m 22s. AIDE was reading the virtual disk as a large host file, not inspecting each guest's filesystem. The read-only scan was interrupted; the existing baseline was retained.

```bash
ps -C aide -o pid,etime,time,%cpu,%mem,stat
sudo lsof -c aide | tail -20
sudo grep -nE '(/srv|qcow2|^!|include)' /etc/aide/aide.conf
```

## Targeted remediation

A local rule was added to /etc/aide/aide.conf.d/99_delorean_vm_exclusions:
```text
!/srv/delorean/vms/.*\.qcow2$
```
The negative rule excludes QCOW2 contents, not all of /srv or the virtualization configuration tree. Validate against the active configuration:
```bash
sudo aide --config-check --config /etc/aide/aide.conf
sudo aide --config /etc/aide/aide.conf --path-check=f:/srv/delorean/vms/delorean-test02.qcow2
```
Observed matching exclusion, with simulated filesystem-type warnings. ISO scanning continued and was confirmed via lsof (~4.08 GB image). The ISO was intentionally retained for supply-chain integrity. Host AIDE does not replace guest-level integrity monitoring; neither can guarantee detection of in-memory kernel tampering.

## Captured scan and triage

| Scan | Result |
|---|---|
| Initial | Cancelled after >35 min; disk open |
| Post-exclusion first check | Completed 23m 21s; summary not retained due terminal scrollback |
| Captured repeat check | Completed 19m 37s; exit 7 |
| Captured total entries | 163,665 |
| Added / removed / changed | 8,651 / 27 / 563 |

These are not equivalent benchmark workloads; the first scan was interrupted and its complete duration is unknown. The full report was captured locally after identifying that the existing /var/log/aide/aide.log contained an older scheduled scan.

```bash
sudo aide --check --config /etc/aide/aide.conf 2>&1 | tee ~/phase4-aide-report.txt
echo "AIDE exit status: ${PIPESTATUS[0]}"
grep -E 'Start timestamp|End timestamp|Total number of entries|Added entries|Removed entries|Changed entries' ~/phase4-aide-report.txt
```

Exit 7 is the combined added (1), removed (2), changed (4) bitmask. It is not a clean integrity result. Report review identified expected-looking runtime files, package/virtualization additions, apparmor and service configuration changes. Targeted path filtering returned no matching sensitive boot, module, SSH, sudo, Auditd, UFW or PAM entries in the final query; that is a limited filter, not an exhaustive review. UID 0 review returned root only; privileged groups reviewed; dpkg -V produced no output. These checks are not proof that all files are trustworthy. Not all integrity differences were individually verified.

## Baseline lifecycle

The active baseline was copied and SHA-256 matched before generation. AIDE --update produced a candidate; the candidate was readable with exit 0 and had a distinct hash. Existing ownership and mode were matched before activation; active candidate and rollback hashes were verified after replacement.

```bash
sudo cp -a /var/lib/aide/aide.db /var/lib/aide/aide.db.pre-phase4
sudo sha256sum /var/lib/aide/aide.db /var/lib/aide/aide.db.pre-phase4
sudo aide --update --config /etc/aide/aide.conf
sudo aide --config /etc/aide/aide.conf --list --before 'database_in=file:/var/lib/aide/aide.db.new' > /dev/null
echo "Exit status: $?"
```

Only after reviewing results and deciding to accept the candidate:
```bash
sudo chown --reference=/var/lib/aide/aide.db /var/lib/aide/aide.db.new
sudo chmod --reference=/var/lib/aide/aide.db /var/lib/aide/aide.db.new
sudo mv /var/lib/aide/aide.db.new /var/lib/aide/aide.db
sudo sha256sum /var/lib/aide/aide.db /var/lib/aide/aide.db.pre-phase4
```

Observed old and backup ~36 MB, candidate ~38 MB. Candidate readability does not validate the trustworthiness of its contents. A fresh post-activation check remains pending; no claim of a clean or reduced difference count against the activated baseline is made. The original report and rollback database remain private, not included in this repository. See [rollback](07-operations-rollback.md).

Evidence: 40–50.
[Aide Disk Scan](../../evidence/phase-04/04-40_aide_virtual_disk_scan_investigation.PNG)
[Aide VM exclusion](../../evidence/phase-04/04-41_aide_vm_exclusion_validation.PNG)
[Aide Post Remediation](../../evidence/phase-04/04-42_aide_post_remediation_scan.png)
[Aide Integrity Scan](../../evidence/phase-04/04-43_aide_integrity_scan_summary.PNG)
[Aide Integrity Change](../../evidence/phase-04/04-44_aide_integrity_change_review.PNG)
[Privileged Account Package](../../evidence/phase-04/04-45_privileged_account_package_validation.PNG)
[Aide Critical](../../evidence/phase-04/04-46_aide_critical_configuration_review.PNG)
[Sensitive file Integrity](../../evidence/phase-04/04-47_sensitive_file_integrity_validation.PNG)
[Aide Baseline Backup](../../evidence/phase-04/04-48_aide_baseline_backup_validation.PNG)
[Aide Candidate Baseline](../../evidence/phase-04/04-49_aide_candidate_baseline_validation.PNG)
[Aide Baseline](../../evidence/phase-04/04-50_aide_baseline_activation.PNG)
