# 07 — Operations, rollback and next phase

## Day-to-day checks

```bash
uptime
free -h
df -h
top                    # q to exit
systemctl --failed
sudo ss -tulnp
sudo ufw status verbose
sudo auditctl -s
sudo auditctl -l
systemctl list-timers --all dailyaidecheck.timer
apt list --upgradable
```

Refresh package metadata on a controlled schedule; review security updates and planned reboot requirements. Periodically run Lynis and archive results with dates. Check AIDE reports and mailbox, review all changes, and retain raw evidence. Monitor disk use and audit dropped-event counters. Confirm scans and workloads are stopped safely before shutdown (sudo poweroff).

## Rollback runbook

These are recovery procedures, not commands to execute as a batch. Use a maintenance window, trusted recovery access and known-good backups. Validate after each change and record the reason and outcome.

| Change | Recovery |
|---|---|
| SSH drop-in | From a retained session or console, move 00-hardening.conf outside the included directory; sudo sshd -t && sudo systemctl reload ssh. Test access; restore strong authentication promptly. |
| UFW | Inspect numbered rules; correct the relevant rule through console. If emergency recovery requires sudo ufw disable, restore firewall protection immediately after access is recovered. Never expose host publicly. |
| Netplan | From console, move the 99-optional-interface.yaml override out of /etc/netplan; sudo netplan generate; sudo netplan try and validate before confirming. |
| Disabled unused services | Restore only the previously recorded enabled state if the workload requires it; for multipath, follow storage dependencies and verify mounts beforehand. |
| LXD group/socket | Restore only if the selected virtualization architecture requires it; recognize root-equivalent privilege implications. Verify membership after fresh login. |
| Auditd rules | Archive current rules and restore prior known-good rule set; sudo augenrules --load and verify with auditctl -l. Avoid globally deleting unrelated rules. Preserve logs. |
| AIDE mail configuration | Restore a known-good /etc/default/aide backup if available or revert only documented modified settings; test local delivery. A backup for every config change was not captured in the project. |
| AIDE local patch | Verify installed package version and original archive hash; restore corresponding original script with cp -a; sudo sh -n on script; regenerate cache and validate. |
| Package updates | Prefer vendor-supported recovery with tested backup/console; boot a known-good installed kernel only if required. Do not blindly downgrade libraries or reinstall obsolete kernels. |
| AIDE baseline | Retain original and approved candidate off-host; only restore an explicitly trusted version, preserve permissions and ownership, validate against correct config. Never overwrite during scan. |

No rollback procedure was independently executed end to end for every control; these are recovery plans. The AIDE script backup was verified, and Netplan's try mechanism provided a rollback window. A physical console or BMC fallback should be independently tested.

## Evidence handling

Private host evidence was stored under /var/log/delorean-audits with restricted directory permissions. It includes the original Lynis report, archived AIDE baseline/report and original patched script. A final audit archive copy was instructed; confirm the exact file exists. Same-host copies do not protect against disk failure or root compromise.

Before sharing:
1. Copy only selected screenshots into a separate staging area; never commit original logs, databases, full configurations, mailboxes, private/public key artifacts, or unredacted screenshots.
2. Permanently cover sensitive addresses, user/path identifiers, BMC details, identifiers and secrets using opaque flattened redactions. Crop unnecessarily exposed data.
3. Export a new PNG and reopen/zoom it to confirm readability and redaction; inspect and strip metadata as needed.
4. Review Git staged changes and history before any public push. Deleting a tracked file later does not remove it from history.

## Next phase: AI-assisted SOC investigation (proposed)

```mermaid
flowchart LR
    E[AIDE / Auditd / APT / package manifests] --> P[Python parser and correlator]
    P --> J[Structured events + provenance]
    J --> M[Read-only MCP tools]
    M --> AI[AI-assisted analyst]
    AI --> H[Human review and approval]
    P --> A[Raw evidence archive]
```

First automation project: build a deterministic AIDE report parser and maintenance correlation engine. Use archived real reports for private testing; use synthetic/redacted fixtures for public code.

- Parse additions, removals, modifications and summary totals; fail safely on mismatches or unknown report structures.
- Group by path and package, compare event time with APT history and independently preserved pre-removal package manifests.
- Classify supported maintenance as expected, routine changes as lower priority only with context, and unexplained or critical changes for investigation. A path prefix alone must never suppress an alert.
- Preserve raw evidence and provenance, classify coverage gaps and unknowns explicitly, and keep an immutable record of analyst decisions.
- AI receives compact summaries with evidence references and can request read-only details. It is not trusted to execute remediation, approve a baseline, or discard alerts. Treat log content as untrusted input and restrict MCP tool permissions.
- Test mixed legitimate maintenance and unrelated critical file deletion; prove that anomalous events remain visible.
- Measure parser reconciliation rate, verified classification precision, false negatives on fixtures, and analyst time saved.

Future work also includes structured storage, off-host backup, VM/network isolation, container infrastructure and centralized SOC tooling. None is represented as deployed in Phase 1.
