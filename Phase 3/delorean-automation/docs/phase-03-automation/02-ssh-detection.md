# 02 — SSH collection and detection

The SSH collector invokes journalctl with JSON output, extracts each MESSAGE field and labels it INFO or ALERT. It reads up to 20 entries within a 24-hour window. It does not rewrite the journal.

Detection patterns: failed password, failed publickey, invalid user and authentication failure. Case-insensitive matching provides a simple signature-based rule, appropriate for the existing key-only SSH configuration.

## Validation

```bash
python -m py_compile scripts/log_collector.py
python scripts/log_collector.py
```

Initial collection and normal classifications were observed. A runtime NameError occurred when the detection block was outside its intended function/loop; correcting indentation restored per-event classification.

## Controlled test

From the authorized lab host only:

```bash
ssh -o BatchMode=yes -o PubkeyAuthentication=no -o PasswordAuthentication=no delorean-test-invalid@localhost
python scripts/log_collector.py
```

The collector displayed two ALERT entries following the test. The original messages were redacted, so the exact individual triggers cannot be independently confirmed. No password authentication or firewall settings were weakened.

## Limitations

A single failure is not proof of an attack. The collector does not yet extract IPs and timestamps, aggregate repeated failures, maintain journal cursors, prevent duplicates, or distinguish successful authentication after failed attempts. A 20-entry cap can miss events under high volume.

[03-03 — Log Collector](../../evidence/phase-03/03-03-log-collector.PNG)
[03-04 — Signature Based Detection](../../evidence/phase-03/03-04-signature-based-detection.png)
[03-05 — Controlled SSH Detection](../../evidence/phase-03/03-05-controlled-ssh-detection.PNG)
