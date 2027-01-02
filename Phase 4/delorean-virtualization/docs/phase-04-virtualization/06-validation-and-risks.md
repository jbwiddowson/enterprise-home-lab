# 06 — Host security regression and outstanding risks

## Observed regression results

| Control | Result |
|---|---|
| SSH, Auditd and libvirtd | Active |
| UFW | Active; incoming deny, outgoing allow, routed deny; logging enabled |
| SSH | Effective sshd -T output: root login, password, keyboard-interactive, host-based, Kerberos, GSSAPI and empty passwords disabled; public key enabled; AuthenticationMethods any with other checked methods disabled |
| Auditd | Enabled; lost events 0; backlog 0; 10 rules loaded across account/identity (4), privilege (2), SSH (2), firewall (1), audit (1) |
| Systemd | 21 timers listed; zero failed units at time of check |
| AIDE | Exclusion matched; new baseline active; post-activation full check pending |
| Phase 3 Python environment | Python 3.14.4; three collectors present and syntax checks passed |
| SSH collector | Retrieved SSH authentication events; key authentication observed |
| Audit collector | Successfully queried five categories; no recent matching events in displayed result |
| AIDE collector | Parsed existing scheduled report and classified findings; report not verified against newly activated baseline |
| Lynis | 66/100, down from 67; 266 tests, 1 plugin, 3 warnings, 46 suggestions |

Representative validation commands:
```bash
sudo systemctl is-active ssh auditd libvirtd
sudo ufw status verbose
sudo auditctl -s
sudo auditctl -l
sudo sshd -T
systemctl list-timers --all --no-pager
systemctl --failed --no-pager
sudo lynis audit system --quick
sudo grep '^warning\[\]=' /var/log/lynis-report.dat
sudo grep -c '^suggestion\[\]=' /var/log/lynis-report.dat
```

The custom Phase 3 collectors were manually executed from the existing project virtual environment. No custom cron or systemd schedule was identified. The log collector reads a limited window of up to 20 SSH events; comprehensive continuous monitoring and alert delivery are deferred.

## Lynis warnings

- NETW-3015 for vnet0 and vnet1: both mapped to the intended virtual guests (test02=vnet0, test01=vnet1 at validation). Promiscuous mode is consistent with virtual switching, but membership alone does not establish absence of risk. Interface names are dynamic.
- MAIL-8818: SMTP banner information exposure remains outstanding; guest connection to host bridge TCP/25 timed out. Review actual service need/binding and banner separately.
- The hardening index is a heuristic, not a security score guaranteeing protection. Lynis reported no detected intrusion software or malware scanner; existing AIDE/Auditd should not be confused with comprehensive endpoint detection.

## Outstanding risks and next actions

| Priority | Risk / evidence limit | Next action |
|---|---|---|
| High before attack simulation | Partial UDP, IPv6 link-local and host access testing; default NAT still active | Verify full intended paths, deny unnecessary guest-to-host services, confirm actual owned LAN gateway, prohibit unintended NAT attachments; use benign simulations only until controls pass |
| High | Candidate AIDE baseline accepted after targeted, not exhaustive review; no fresh post-activation check | Preserve old baseline/report; review remaining differences as warranted; capture next scheduled scan and validate exit code and summary |
| Medium | Dynamic QCOW2 contents excluded | Monitor guest files inside each guest; preserve host libvirt/configuration monitoring; implement separate VM backups and restore tests |
| Medium | VM clone shares initial credentials and possibly additional guest identities | Rotate credentials, verify guest-specific identities; harden guests independently |
| Medium | Libvirt management highly privileged | Review authorized group membership periodically; preserve key-based management access |
| Medium | Host SMTP warning and 46 Lynis suggestions | Review against actual service needs and compatibility, prioritize rather than blindly apply |
| Medium | Custom collectors manually invoked; Auditd rules not individually retested | Add measured scheduling, controlled test events, alert delivery and coverage improvements |
| Medium | Older CPU, no demonstrated IOMMU/secure guest support | Validate each future guest's requirements; do not assume Windows 11 support |
| Medium | VM backup/reboot recovery not a complete DR test | Back up off-host; test restore with spare storage; confirm pool mount and network bindings before boot |
| Medium | Offline guests cannot receive normal updates | Design a controlled, temporary update workflow without exposing the testing segment; revalidate isolation afterward |

Evidence: 36–39, 45–50, 51–59. Status: hands-on phase complete for the demonstrated scope, with explicit deferred validation.
[Host Security Service Validation](../../evidence/phase-04/04-36_host_security_service_validation.PNG)
[SSH Hardening Validation](../../evidence/phase-04/04-37_ssh_hardening_validation.PNG)
[SSH Authentication Methods](../../evidence/phase-04/04-38_ssh_authentication_methods.PNG)
[System Timer Validation](../../evidence/phase-04/04-39_system_timer_validation.PNG)
[Privileged Account and Package Validation](../../evidence/phase-04/04-45_privileged_account_package_validation.PNG)
[AIDE Critical Configuration Review](../../evidence/phase-04/04-46_aide_critical_configuration_review.PNG)
[Sensitive File Integrity Validation](../../evidence/phase-04/04-47_sensitive_file_integrity_validation.PNG)
[AIDE Baseline Backup Validation](../../evidence/phase-04/04-48_aide_baseline_backup_validation.PNG)
[AIDE Candidate Baseline Validation](../../evidence/phase-04/04-49_aide_candidate_baseline_validation.PNG)
[AIDE Baseline Activation](../../evidence/phase-04/04-50_aide_baseline_activation.PNG)
[Monitoring Collector Discovery](../../evidence/phase-04/04-51_monitoring_collector_discovery.PNG)
[Monitoring Environment Validation](../../evidence/phase-04/04-52_monitoring_environment_validation.PNG)
[Collector Source Validation](../../evidence/phase-04/04-53_collector_source_validation.PNG)
[SSH and Audit Collector Validation](../../evidence/phase-04/04-54_ssh_audit_collector_validation.PNG)
[AIDE Collector Validation](../../evidence/phase-04/04-55_aide_collector_validation.PNG)
[Audit Rule Regression Validation](../../evidence/phase-04/04-56_audit_rule_regression_validation.PNG)
[Post-Virtualization Lynis Audit](../../evidence/phase-04/04-57_post_virtualization_lynis_audit.PNG)
[Lynis Warning Review](../../evidence/phase-04/04-58_lynis_warning_review.PNG)
[Virtual Interface Warning Validation](../../evidence/phase-04/04-59_virtual_interface_warning_validation.PNG)