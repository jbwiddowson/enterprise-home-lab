# Project Delorean — Linux Server Hardening & Security Monitoring

**Phase 1 | December 2026 | Personal cybersecurity laboratory**

Project Delorean is a physical Ubuntu server being prepared as a foundation for security engineering, SOC automation, and future AI-assisted investigations. Phase 1 focused on discovering assets, reducing unnecessary exposure, implementing preventive and detective controls, and validating them against real system activity.

## Results at a glance

| Measure | Result |
|---|---|
| SSH access | Passphrase-protected Ed25519 key login verified after hardening |
| Host firewall | UFW enabled; local IPv4 SSH allowance, default-deny inbound |
| Network initialization | ~120-second timeout reduced to ~2-second successful wait |
| Audit logging | Ten persistent audit rules; SSH configuration activity observed |
| File integrity monitoring | Deliberate test-file creation detected; local automated reporting validated |
| Investigation | 40,890 reported removals analyzed; most associated with old kernel packages |
| Software remediation | AIDE cache growth reproduced, patched, and tested |
| Lynis hardening index | 65 → 62 → 67; vulnerable-package warning cleared in final audit |

The Lynis index is a tool-specific score, not a percentage of security or compliance. No claim of complete compromise-free status is made.

## Architecture

```mermaid
flowchart TB
    W[Trusted Windows admin workstation] -->|SSH with key| S[Ubuntu host: Delorean]
    R[Home router] --- N[Ethernet switch]
    N --- S
    N --- W
    M[Separate server management interface] -. management path .- S
    subgraph Host security controls
      F[UFW and OpenSSH]
      A[Auditd]
      I[AIDE]
      P[Postfix + s-nail: local reports]
      L[Lynis assessments]
    end
    S --- F
    S --- A
    S --- I
    I --> P
    S --- L
```

Logical illustration, not a complete physical wiring or trust-boundary inventory. The remote management interface has not been independently assessed in Phase 1.

## Technical documentation

- [Infrastructure and initial discovery](docs/phase-01-hardening/01-infrastructure.md)
- [System hardening and network remediation](docs/phase-01-hardening/02-hardening.md)
- [Auditd deployment and validation](docs/phase-01-hardening/03-auditd.md)
- [AIDE deployment and alert investigation](docs/phase-01-hardening/04-aide.md)
- [AIDE software defect case study](docs/phase-01-hardening/05-defect-remediation.md)
- [Final assessment, risk register and validation](docs/phase-01-hardening/06-final-assessment.md)
- [Operations, rollback and next phase](docs/phase-01-hardening/07-operations.md)
- [Evidence index and screenshot checklist](evidence/README.md)
- [Configuration excerpts](configs/examples/README.md)

## Status and scope

Phase 1 implementation is complete with documented residual risks. AIDE baseline reconciliation and device-link monitoring discrepancies remain open. The original baseline was retained rather than automatically trusting unverified changes. Future Python correlation and AI/MCP capabilities are proposed, not implemented.

This repository is a retrospective of work performed on an authorized personal lab. It is reconstructed from terminal screenshots and operator reports shared during the project; no independent live-server verification was performed for this package. See the validation matrix for evidence strength. Configuration excerpts are reference material, not a blanket deployment script.

**Publication:** No raw logs, credential artifacts, real network addresses, device identifiers, or screenshots are included. Add only reviewed, flattened, sanitized evidence before publishing.
