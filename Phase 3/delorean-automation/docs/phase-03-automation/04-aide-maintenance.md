# 04 — AIDE baseline maintenance and troubleshooting

This maintenance was documented in writing rather than separately numbered screenshots, consistent with the operator's decision to avoid duplicating the Phase 1 investigation.

## Initial assessment

AIDE 0.19.2 was operational with its existing daily timer and a December 23 baseline. The December 29 report showed 155,030 current entries and extensive differences. The earlier Phase 1 investigation had already identified kernel maintenance and a local AIDE configuration-generation issue.

| Metric | Before | After refresh |
|---|---:|---:|
| Added | 42,110 | 1 |
| Removed | 81,795 | 0 |
| Changed | 3,307 | 7 |
| Total differences | 127,212 | 8 |
| Exit code | 7 | 5 |

The reduction was 99.994% (rounded). AIDE's exit bits 1, 2 and 4 indicate added, removed and changed entries respectively. These combinations are not execution failures. The initial check took approximately 18 minutes and peaked at approximately 11.9 GiB RAM.

## Investigation and trust decision

Package history, removed-path groupings, and filesystem reports were reviewed. Approximately 99.86% of removed entries were under /usr/src and /usr/lib, primarily associated with older kernel headers and modules. Storage and maintenance changes matched Phase 2 work. The sudoers ctime change coincided with a sudo package upgrade; visudo -c and dpkg -V sudo showed no reported problems. Effective SSH settings still disabled root login, passwords and keyboard-interactive authentication while allowing public keys.

Not every difference was independently verified. Baseline refresh was an operator-approved trust decision based on the reviewed evidence rather than proof of a compromise-free host.

## Recovery and baseline refresh

Original baseline was copied without overwriting an existing backup and SHA-256 values were compared.

```bash
sudo cp -an /var/lib/aide/aide.db /var/lib/aide/aide.db.phase1.bak
sudo sha256sum /var/lib/aide/aide.db /var/lib/aide/aide.db.phase1.bak
systemctl is-active dailyaidecheck.service
sudo aideinit --help
sudo aideinit --yes
```

The operator confirmed the prompt to overwrite the active baseline. The active and candidate databases then had matching SHA-256 hashes; the prior baseline remained preserved.

A subsequent service start encountered a systemd start-rate limit. After reviewing the service journal and confirming no active scan, the failure counter was reset and the check restarted.

```bash
sudo journalctl -u dailyaidecheck.service -n 30 --no-pager
pgrep -a -x aide
sudo systemctl reset-failed dailyaidecheck.service
sudo systemctl start dailyaidecheck.service
grep -Ei 'exit code|total number|added entries|removed entries|changed entries|found differences|no differences' /var/log/aide/aide.log | head -n 15
```

The new report showed one added runtime journal stream and seven changes associated with shell history, sudo timestamps, system cache/status, AIDE logs, Auditd logs and sysstat. These were consistent with normal system activity; no unexpected critical configuration entries were reported. No monitoring rule modifications were needed.

## Rollback and future maintenance

Preserve both old and new baselines before any rollback; confirm no scan is active and coordinate with the timer. Restore the trusted backup only after deliberate review and verify its checksum, ownership and permissions. A check against an older baseline may reintroduce previously expected alerts. Never automatically approve an unknown candidate database. Keep backups off-host where practical.

If widespread differences recur immediately after a baseline refresh, review scan scope and transient directories rather than repeatedly initializing. Ensure that any exclusions preserve critical authentication, firewall, audit and integrity-monitoring paths.

[03-09 - Audit Testing](../../evidence/phase-03/03-09-aide-validation.PNG).
