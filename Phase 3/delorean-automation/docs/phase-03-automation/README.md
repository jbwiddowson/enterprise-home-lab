# Phase 3 — Build overview

The third phase adds a lightweight, manually operated security monitoring workflow to the existing Ubuntu host. It does not install an enterprise SIEM or hypervisor.

| Stage | Scope | Status |
|---|---|---|
| 03-01–02 | Baseline validation, virtual environment | Observed |
| 03-03–05 | SSH journal collection, classification and test | Observed |
| 03-06–08 | Auditd rules, collector and controlled test | Observed |
| 03-09 | AIDE infrastructure validation | Observed |
| Maintenance | Baseline investigation, backup, refresh and verification | Observed / operator-reported; written only |
| 03-10–11 | AIDE parsing and file classification | Observed |
| Deferred | Simulated high-severity testing, automated correlation, scheduling | Planned |

## Implementation sequence

1. Validate existing controls and resources.
2. Isolate Python tooling from the OS.
3. Collect SSH events and label authentication failures.
4. Collect keyed audit events using existing authorized read access.
5. Refresh and verify the outdated AIDE baseline after reviewing changes.
6. Parse AIDE report summaries and classify changed paths.
7. Preserve the scripts and transition to Phase 4.

See the root README for architecture and results, and the [evidence index](../../evidence/phase-03/README.md) for numbered screenshot references.
