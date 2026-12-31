# Collector source examples

These are sanitized reproductions of the Phase 3 learning scripts, not live-host file exports. They use only Python's standard library and rely on existing authorized log access. Run manually from the project venv. Do not execute these user-editable scripts as root.

```bash
python scripts/log_collector.py
python scripts/audit_collector.py
python scripts/aide_collector.py
```

The examples retain the demonstrated scope. The audit collector recognizes no-match messages on either output stream as a small portability improvement. The AIDE classifier uses the current user's home directory instead of embedding an account name. The outstanding limitations are in the phase documentation.
