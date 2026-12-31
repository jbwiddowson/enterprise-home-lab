# 05 — AIDE report parsing and file classification

The collector reads /var/log/aide/aide.log and uses regular expressions to extract the exit code and counts for total, added, removed and changed entries. This avoids launching an additional resource-intensive scan.

Observed output: total 155,038; added 1; removed 0; changed 7; exit code 5. The collector generated an alert for integrity differences.

The second iteration maps each listed file to an initial severity using the report sections and path rules.

| Severity | Example |
|---|---|
| CRITICAL | /etc/shadow, /etc/passwd, /etc/group, /etc/gshadow, /etc/sudoers |
| HIGH | SSH, sudoers.d, Auditd, UFW or AIDE paths; deleted logs |
| INFO | Routine runtime/log changes and selected known cache files |
| MEDIUM | Other paths |

These are custom preliminary rules, not official AIDE severities. Eight observed file differences were parsed and classified. Higher-risk simulated cases were not yet executed.

## Troubleshooting

An initial code append did not save. A shell heredoc was subsequently pasted into the Python editor, producing a runtime NameError for cat. The file was replaced with the complete Python script and rerun successfully. Neither the AIDE configuration nor the active database was affected by this Python editing defect.

## Limitations

The parser assumes the report contains the latest completed check and uses the first matching summary. It does not verify freshness, report completeness, or reconcile all emitted file rows with summary counts. A removed log is high severity, but changed logs currently receive INFO, which could conceal tampering. Rules require refinement before relying on them for security response.

[03-10 - Audit Testing](../../evidence/phase-03/03-10-Aid-Collector-Implementation.PNG)
[03-11 - Audit Testing](../../evidence/phase-03/03-11-Aide-file-Classification.PNG)