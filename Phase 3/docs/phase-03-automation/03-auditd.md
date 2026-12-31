# 03 — Auditd collection and validation

## Existing audit controls

```bash
sudo auditctl -s
sudo auditctl -l
sudo ausearch -ts recent -i | tail -n 40
sudo ls -l /var/log/audit/audit.log
id
```

Auditd was enabled, with zero lost events and zero backlog at validation; backlog limit 8192. The rules were not immutable. The active audit log was owned by root and group adm, mode 640. Existing account membership permitted collection without sudo; no permission changes were made.

| Key | Monitored activity |
|---|---|
| identity | Account database changes / watched access |
| privilege | Sudoers configuration |
| ssh_config | SSH configuration |
| firewall_config | UFW configuration |
| audit_config | Audit configuration |

The Python collector queries each key using ausearch -ts recent -i. It displays the matching audit records or a no-event/error status.

## Controlled validation

The following command was performed by the operator once on the authorized host. It opens the file for writing but does not write or truncate it:

```bash
sudo python3 -c 'import os; fd = os.open("/etc/passwd", os.O_WRONLY); os.close(fd)'
sudo ausearch -k identity -ts recent -i
python scripts/audit_collector.py
```

An identity event was observed with a successful openat operation, /etc/passwd PATH, python3 process, O_WRONLY access and root effective privileges. The original audit user ID identified the logged-in operator (redacted here). Related records shared an audit event ID.

This demonstrates that Auditd captured an access operation; it does not prove that any file content changed. AIDE provides complementary integrity comparison.

[03-06 — Audit Collector](../../evidence/phase-03/03-06-Audit-Collector.PNG)
[03-07 — Audit Pass](../../evidence/phase-03/03-07-Audit-CollectorPass.PNG)
[03-08 - Audit Testing](../../evidence/phase-03/03-08-Audit-Detection-testing.PNG)