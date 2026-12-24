# Configuration excerpts

These files illustrate Phase 1 settings. They are not a full backup, deployment bundle or universal hardening standard.

- 00-hardening.conf: SSH drop-in; verify include order, Match rules, key access and console fallback.
- 50-delorean.rules: audit rules; verify paths and existing rules before loading.
- 99-optional-interface.yaml: sanitized Netplan fragment; substitute actual unused interface ID and use netplan try.
- aide-defaults.conf: excerpt only; merge reviewed settings into installed package defaults. Do not replace the whole file.

See [rollback guidance](../../docs/phase-01-hardening/07-operations.md). No private configuration, network identifiers or credential materials are included.
