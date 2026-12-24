# 03 — Auditd: detective control

## Why auditd?

Linux audit records can reveal which authenticated user initiated a security-relevant operation, what executable performed it, which path was involved and whether it succeeded. This supports SOC investigation and accountability. It is not a complete EDR or SIEM.

## Implementation

Auditd 4.1.2 was observed. Initial rules list was empty. Installed packages:

```bash
sudo apt install auditd audispd-plugins
sudo systemctl status auditd --no-pager
sudo auditctl -l
```

Ten persistent file/directory watches were placed in /etc/audit/rules.d/50-delorean.rules (see [example](../../configs/examples/50-delorean.rules)).

| Key | Scope |
|---|---|
| identity | passwd, shadow, group, gshadow |
| privilege | sudoers and sudoers.d |
| ssh_config | sshd_config and sshd_config.d |
| firewall_config | UFW directory |
| audit_config | Audit configuration directory |

Traditional watch syntax was chosen for clarity; auditctl issued a performance advisory about older watch rules. Consider modern syscall rules after measuring throughput and validating equivalent coverage.

```bash
sudo augenrules --load
sudo auditctl -l
sudo auditctl -s
```

## Controlled test

The test creates an empty SSH configuration file without reloading SSH, then removes it. Use only on the owned lab after checking that the path does not already exist.

```bash
sudo touch /etc/ssh/sshd_config.d/audit-test.conf
sudo ausearch -k ssh_config -ts recent -i
sudo rm /etc/ssh/sshd_config.d/audit-test.conf
sudo ausearch -k ssh_config -ts recent -i
```

| Field | Investigative meaning |
|---|---|
| auid | Original login identity |
| uid / euid | Real / effective identity of process |
| exe | Executable |
| name | File path |
| success | Operation outcome |
| key | Rule classification |

## Validation

- Ten rules appeared in the loaded rule list and persisted after reboot.
- Audit status showed enabled, zero lost audit records and zero backlog at the time checked.
- SSH configuration-related events were observed; operator reported performing the test. The retained screenshot did not show the complete creation and deletion event pair, so recapture both for stronger evidence if required.
- Log storage is local; centralized forwarding, retention guarantees, tamper resistance and alert delivery still need design.

Auditd and AIDE complement each other: auditd records actions on selected paths; AIDE reports differences against its stored reference. No assertion is made that auditd captures every file change on the host.

E09 in the 
[Auditd](../../evidence/09-auditd-validation.png).
