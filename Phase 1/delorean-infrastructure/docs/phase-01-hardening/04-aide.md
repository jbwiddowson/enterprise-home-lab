# 04 — AIDE: file integrity monitoring and investigation

## Purpose

AIDE (Advanced Intrusion Detection Environment) compares monitored filesystem objects with a previously recorded database of hashes and attributes. It detects changes, not intent. Legitimate package updates, logs, and runtime files may generate differences. A baseline is a reference state, not proof of prior system cleanliness.

### Versions and configuration

AIDE 0.19.2, packages aide/aide-common 0.19.2-3, were observed on the host. Default Ubuntu monitoring rules were retained initially. The daily service runs under a dedicated _aide account with restricted capabilities; a root cache-building service generates privileged device information.

```bash
sudo apt install aide aide-common
aide --version
sudo ls -l /etc/aide/
systemctl list-timers --all | grep -i aide
sudo aideinit
sudo ls -lh /var/lib/aide/
sudo sha256sum /var/lib/aide/aide.db /var/lib/aide/aide.db.new
```

Initial database and candidate were each about 45 MB and had matching hashes. Initial creation and subsequent broad scans were resource-intensive (~14 minutes per observed daily scan). Both files had restrictive permissions. A local archive of the active reference was created and later compared with the active file; hashes matched. An independent off-host copy is still recommended.

## Detection test

A harmless file was created at /etc/ssh/sshd_config.d/aide-test.txt, then the distribution's scheduled scan service was triggered.

```bash
sudo touch /etc/ssh/sshd_config.d/aide-test.txt
sudo systemctl start --no-block dailyaidecheck.service
systemctl status dailyaidecheck.service --no-pager
# After completion:
sudo grep -n -C 3 'aide-test.txt' /var/log/aide/aide.log
sudo head -n 40 /var/log/aide/aide.log
```

The report detected the test file as added. It was subsequently removed and did not recur in the second scan. If repeating this test, first verify the test path is not already occupied and preserve the original baseline. Do not modify real SSH settings for this test.

## Unexpected removals and triage

| Result | First scan | Second scan | Post-cache-patch scan |
|---|---:|---:|---:|
| Added | 4 | 31 | 36 |
| Removed | 40,890 | 40,890 | 40,890 |
| Changed | 43 | 58 | 83 |
| Scan errors | 0 | 0 | 0 |

First scan reported 153,826 entries. These counts describe reported filesystem entries, not confirmed malicious events.

The removal entries were grouped by directory and compared with the APT history log. Of 40,890 entries, 21,640 were in one kernel header group, 10,994 in a second header group, and 8,195 in the modules group (40,829 total; ~99.85%). The operator confirmed the module group corresponded to the older generic kernel. APT logs recorded removal of the older 7.0.0-29 kernel packages after the original baseline was made.

The remaining 61 entries included additional kernel-related files, package records and device/runtime paths. Filesystem checks verified the actual LVM volume remained mounted. Some apparently removed device links still existed, including when listed as _aide. The exact monitoring discrepancy was not resolved. Directory grouping and maintenance timing support a legitimate explanation for most removals, but do not prove every path was legitimate or exclude attacker activity.

Read-only investigation examples:

```bash
sudo tail -n 80 /var/log/apt/history.log
sudo grep -A 46 '^Changed entries:' /var/log/aide/aide.log
sudo awk '/^Removed entries:/{p=1;next} /^Changed entries:/{p=0} p && /: \// {sub(/^.*: /,""); split($0,a,"/"); print "/"a[2]"/"a[3]"/"a[4]}' /var/log/aide/aide.log | sort | uniq -c | sort -nr | head -30
lsblk -f
```

The awk command depends on the observed AIDE report format. Future parsers should validate counts against the summary, preserve complete paths, handle delimiters and unusual names, and flag parse failures rather than dropping entries.

### Alert reporting remediation

Initial scan succeeded but local mail reporting failed. Package documentation indicated that the unprivileged service could use s-nail through local SMTP rather than the restricted traditional delivery path.

- Postfix was configured Local only and loopback SMTP was observed.
- Installed s-nail; test to bare root failed. Test to root@localhost succeeded under the _aide account.
- Explicitly set MAILTO=root@localhost, QUIETREPORTS=no and SILENTREPORTS=no in /etc/default/aide. Left automatic mail-command selection in place.
- Repeated a full scan; the automated report appeared in the root mailbox. One scan took 861 seconds, about 14m 21s.
- The report hash can support consistency checking, not independent authenticity if mail and logs share a trust boundary.

```bash
sudo ss -ltnp 'sport = :25'
echo "Local AIDE reporting test" | sudo -u _aide s-nail -S mta=smtp://127.0.0.1:25 -s "FIM test" root@localhost
sudo tail -n 30 /var/mail/root
```

Service start-rate limiting (one start per two-hour interval observed) was encountered during repeated validation. The counter was reset during controlled testing only, without disabling the permanent safeguard. Do not start concurrent scans.

## Baseline decision

The active original reference remains in place. Candidate AIDE database was approximately 36 MB at one checkpoint; no approval or automatic replacement is claimed. COPYNEWDB=no intentionally prevents accepting unreviewed changes. The old kernel removals repeat because the same baseline is still used.

Before approval, reconcile removals and modifications against maintenance history, explicitly resolve or accept the known device discrepancy with documented coverage impact, preserve a protected off-host copy, verify database ownership/mode and select the reviewed candidate from the exact approved scan. Do not promote a newly overwritten candidate without review. AIDE's cache fix is documented separately and did not remove the discrepancy.

E10–E15 in the 
[Aide](../../evidence/10-aide-initialization).
[AideTest](../../evidence/11-aide-test-detection.png)
[Kernel-Maintenance](../../evidence/12-kernel-maintenance.png)
[Removal-Groups](../../evidence/13-removal-groups)
[AideReport](../../evidence/14-aide-reporting.png)
[Baseline-Integrity](../../evidence/15-baseline-integrity.png)

[AIDE command manual](https://manpages.debian.org/experimental/aide/aide.1.en.html), installed package documentation (/usr/share/doc/aide-common/README.Debian.gz), and local service/configuration inspection. The manual describes initialization/check/update semantics; host-specific paths and values came from the observed installation.
