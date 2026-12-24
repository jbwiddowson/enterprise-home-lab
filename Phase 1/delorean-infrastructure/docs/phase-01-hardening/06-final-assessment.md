# 06 — Final assessment and residual risk register

## Validation terminology

- **Observed:** terminal output/screenshot described in project conversation.
- **Operator verified:** operator reported success; full underlying output may not be retained.
- **Configured:** setting was implemented or instructed, but an independent outcome test is not documented.
- **Open:** further assessment or remediation required.

Claims below use conversation history as evidence. This package did not reconnect to the host, inspect raw server logs, or independently reread every screenshot.

| Control | Phase 1 result | Evidence strength |
|---|---|---|
| Asset inventory | CPU/RAM/disk/OS/network inventory established | Observed |
| SSH | Key login succeeded after hardening; password-only connection denied | Operator verified; initial settings observed |
| Root login | Configured off | Configured; negative root test absent |
| UFW | Default deny inbound, local SSH allowance, IPv6 enabled | Operator verified; external testing absent |
| Updates | Kernel update and clean failed-service check; glibc warning later cleared | Observed |
| Least functionality | ModemManager and multipath no longer enabled; storage usable | Observed |
| LXD group/socket | Removal/disable instructed | Final state not independently captured |
| Startup recovery | Timeout ~120s → successful ~2s | Observed |
| Auditd | Ten rules loaded and persisted; zero lost events at checkpoint | Observed |
| AIDE | Test addition detected and removed after test | Observed |
| Scheduled FIM and reporting | Timer configured; automated local mail delivered | Observed |
| Cache defect | One-line fix; repeated 846-byte generation | Observed |
| Baseline approval | Original retained | Open |

## Lynis trend

| Assessment | Hardening index | Context |
|---|---:|---|
| Initial automated audit | 65 | Lynis 3.1.6; 0 warnings and 45 suggestions |
| After new security tooling | 62 | Package security warning and new checks seen |
| Final reassessment | 67 | Vulnerable-package warning cleared; SMTP banner warning remained |

The first audit was after manual SSH/firewall/service hardening, not a pristine install score. New services and available security updates altered the assessed surface; exact attribution of score differences was not independently calculated. This index is not a percentage or compliance certification.

Six glibc-related packages were flagged: libc6, libc-bin, libc-dev-bin, libc6-dev, libc-gconv-modules-extra, locales. Package updates were available and applied. The final result showed only the SMTP banner warning. Postfix was observed listening locally, limiting exposure; this is not a guarantee against all abuse.

## Risk register

Qualitative priority estimates are contextual lab judgments, not CVSS ratings.

| ID | Residual finding | Priority | Treatment / closure criterion |
|---|---|---|---|
| R01 | Unreconciled AIDE baseline and repeated removals | High | Review raw paths, package evidence and candidate coverage before human approval; retain original until review |
| R02 | AIDE device-link false-removal hypothesis | Medium | Reproduce with consistent execution environment; verify path coverage or formally document exclusion impact |
| R03 | Old CPU and unknown firmware/BMC patch status | High | Inventory firmware, isolate management plane, assess mitigations; replace/limit workloads as necessary |
| R04 | Locally patched AIDE script | Medium | Track installed version and vendor update; confirm vendor fix and remove local workaround when appropriate |
| R05 | SMTP banner disclosure (localhost) | Low | Validate loopback restriction after changes; optionally refine banner or document acceptance |
| R06 | Local-only evidence; single visible disk | High | Off-host encrypted backups, restore testing, log retention and independent integrity reference |
| R07 | Router, external IPv6 and BMC exposure not tested | High | Verify router rules and management isolation, test only authorized endpoints; no public port forwarding |
| R08 | DHCP address and broad local subnet SSH rule | Medium | Stable addressing or reservation, narrower management policy if practical |
| R09 | Audit log volume, retention, hardening and forwarding | Medium | Define retention, disk capacity, alert threshold, independent log collection and integrity controls |
| R10 | LXD/optional service and root-login validation incomplete | Medium | Capture current group/socket/SSH effective settings and relevant negative tests |
| R11 | Unresolved Lynis suggestions | Medium | Risk-based review (hash algorithms, package residuals, kernel tunables, etc.); no blind scoring changes |

## Closure statement

Phase 1 delivered a functional initial baseline and validated core preventive/detective controls with explicitly tracked open risks. It is not an attestation of enterprise production readiness, breach absence, complete audit coverage or CIS/NIST compliance. Phase 2 may proceed in a controlled lab while tracking remediation, particularly baseline approval and host/management exposure. Before adding untrusted workloads, resolve isolation and recovery gaps.

E20–E22 in the 
[Initial Score](../../evidence/20-lynis-initial.png).
[Patch Validation](../../evidence/21-patching-validation.png)
[Final Score](../../evidence/22-lynis-final.png)