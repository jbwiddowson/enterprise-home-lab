# Project Delorean — Phase 3: Python Security Automation & Detection Engineering

**December 29, 2026 | Personal cybersecurity laboratory**

Phase 3 expanded the hardened Ubuntu host with three Python-based security collectors for SSH authentication, Linux Auditd events and AIDE file integrity reports. The objective was to learn the underlying collection, parsing and detection processes used by security monitoring platforms while preserving the Phase 1 hardening controls and Phase 2 storage and recovery infrastructure.

## Results at a glance

| Measure | Observed result |
|---|---|
| Python environment | Python 3.14.4; isolated project virtual environment |
| Host resources | 50 GiB RAM; approximately 49 GiB available; 373 GiB available in VM storage |
| SSH event collection | JSON-formatted journal entries parsed successfully |
| SSH detection | Keyword-based INFO/ALERT classification; controlled invalid-user test generated alerts |
| Auditd status | Enabled; five monitored categories; zero lost events and backlog at validation |
| Auditd collection | Successful non-root collection using existing authorized access; no permission changes |
| Controlled audit test | Write-mode open of /etc/passwd recorded without modifying file contents |
| AIDE maintenance | Original baseline preserved; new active baseline hash matched candidate |
| Integrity differences | 127,212 reduced to 8 (99.994% reduction) |
| AIDE collector | Parsed report totals and exit code; classified eight individual entries |
| Event correlation | Manual investigative correlation demonstrated; automated cross-source engine deferred |
| Continuous monitoring | Existing AIDE timer verified; Python collectors remain manually invoked |

## Architecture

```mermaid
flowchart TB
  H["Hardened Ubuntu host"] --> S["SSH / systemd journal"]
  H --> A["Auditd / ausearch"]
  H --> F["AIDE scheduled integrity reports"]
  S --> P["Python SSH collector"]
  A --> Q["Python Auditd collector"]
  F --> R["Python AIDE collector"]
  P --> I["Authentication labels"]
  Q --> J["Audit event categories"]
  R --> K["Integrity statistics and severity"]
  I -. future .-> C["Automated event correlation"]
  J -. future .-> C
  K -. future .-> C
  C -. future .-> T["Unified alerts / SIEM integration"]
```

Solid lines represent demonstrated functionality; dashed lines represent deferred work. The Python collectors read existing telemetry rather than replacing SSH, Auditd or AIDE.

## Documentation

- [Phase 3 build overview](docs/phase-03-automation/README.md)
- [01 — Environment preparation and isolation](docs/phase-03-automation/01-environment.md)
- [02 — SSH collection and detection](docs/phase-03-automation/02-ssh-detection.md)
- [03 — Auditd collection and validation](docs/phase-03-automation/03-auditd.md)
- [04 — AIDE baseline maintenance and troubleshooting](docs/phase-03-automation/04-aide-maintenance.md)
- [05 — AIDE report parsing and file classification](docs/phase-03-automation/05-aide-collector.md)
- [06 — Validation, operations and outstanding risks](docs/phase-03-automation/06-validation-and-risks.md)
- [Evidence index and screenshot placeholders](evidence/phase-03/README.md)
- [Collector source examples](scripts/README.md)

## Evidence standard

**Observed** means a screenshot in the project conversation supported the result. **Operator-reported** means the user confirmed a step without a separately retained output. **Planned / unverified** means execution evidence was insufficient or the work was deferred. This documentation is retrospective and does not rely on direct server access.

Phase 3 is complete for the demonstrated standalone collector scope. Automated correlation, higher-severity simulated classification tests, deduplication, continuous Python execution and alert delivery are outstanding. The scripts are portfolio examples reconstructed from the demonstrated code, rather than byte-for-byte exports from the live host.

No raw evidence, credentials, actual logs, baseline databases or screenshots are included. Add reviewed, sanitized screenshots using the evidence index.

## Skills demonstrated

- Ubuntu and Python environment administration
- Structured security log collection and processing
- Signature-based authentication detection and controlled testing
- Auditd analysis and Linux privilege attribution
- File integrity monitoring, baseline lifecycle and alert triage
- Detection rule design and severity classification
- Troubleshooting Python scope, terminal editing and service failures
- Technical documentation and security validation

## Next phase

Phase 4 — KVM/QEMU virtualization and network isolation. The previously planned virtualization deployment was moved to Phase 4 when Python security automation was inserted into the roadmap. Existing Ubuntu hardening and dedicated VM storage will be preserved.

## Repository usage

This is a standalone Phase 3 repository README. Keep the Phase 1 and Phase 2 documentation separate. Add sanitized evidence under [the Phase 3 evidence index](evidence/phase-03/README.md). Do not publish unreviewed screenshots, genuine security logs, local account names, IP addresses or backup data.
