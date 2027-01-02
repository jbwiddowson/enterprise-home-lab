# Phase 4 build overview

## Objectives and scope

Preserve the existing Ubuntu host and Phase 1–3 monitoring controls, integrate the previously provisioned VM storage, deploy two test guests, and demonstrate a restricted virtual network. The nine-step work plan was hardware validation, hypervisor installation, service/permission review, VM storage, virtual network, VM deployment, live connectivity, security regression, and documentation.

| Stage | Outcome | Evidence |
|---|---|---|
| 1–3 | Hardware acceleration usable; hypervisor operational | 01–04 |
| 4–5 | Existing mount registered; isolated network configured and inspected | 05–11 |
| 6 | Verified ISO; first guest installed | 12–17 |
| 7 | Containment tests, second guest, internal HTTP and cleanup | 18–35 |
| 8 | Host security regression and AIDE remediation | 36–59 |
| 9 | Standalone documentation prepared | This repository |

See the [root README](../../README.md) for architecture and the [evidence index](../../evidence/phase-04/README.md) for numbered screenshot references. Numbering reflects the operator's naming corrections rather than the preliminary sequence in early notes.

## Scope exclusions

No real malware or exploitation was introduced. The HTTP server served a harmless text file. No production-equivalent SOC, AD domain, SIEM, dedicated firewall appliance or IDS was deployed in this phase. Existing NAT network remains available but test guests were attached only to the isolated lab network.
