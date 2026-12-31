# 06 — Validation, operations and outstanding risks

## Acceptance matrix

| Control / test | Status |
|---|---|
| Existing hardening and audit services available | Observed |
| Isolated Python interpreter | Observed |
| SSH log collection and INFO labeling | Observed |
| Controlled SSH failure alert generation | Observed (details redacted) |
| Auditd query and positive identity event | Observed |
| AIDE baseline backup and active-candidate checksum match | Observed |
| Verification scan with eight explainable differences | Observed |
| AIDE summary and individual file parsing | Observed |
| Critical/high simulated rule tests | Deferred |
| Automated cross-source correlation | Deferred |
| Scheduled Python collector execution and alert delivery | Deferred |

## Operations

Activate the venv and run each script individually. Existing authorized access is sufficient for the demonstrated host; if collection fails, investigate access rather than running editable user scripts as root. Stop on errors, preserve original telemetry, and avoid publishing it. Collector files may be rolled back independently of the monitoring services.

## Risk register

| Risk | Mitigation / future work |
|---|---|
| Limited SSH window and event cap | Journal cursor, timestamps, persistent collection and deduplication |
| Keyword false positives / negatives | Structured parsing, correlation thresholds and controlled tests |
| Broad log/runtime INFO classification | Refine expected paths and change types; detect log tampering |
| Old or incomplete AIDE report | Verify freshness, complete scan marker and counts |
| Existing adm access is broad | Use a narrowly scoped service account or approved export mechanism when automating |
| No automated correlation or notifications | Normalize events, add correlation rules and validate delivery |
| Original baseline on same host | Preserve independently stored, access-controlled backup |
| Aging physical disk / single-host storage | Continue Phase 2 disk monitoring and disaster recovery planning |

## Next phase

Deploy KVM/QEMU/libvirt on the established Ubuntu host, verify hardware acceleration, use dedicated VM storage, design isolated networking, and validate the first guest. Return to the deferred Phase 3 detection enhancements when appropriate.
