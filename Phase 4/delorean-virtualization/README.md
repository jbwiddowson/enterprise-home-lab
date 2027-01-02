# Project DeLorean — Phase 4: KVM/QEMU Virtualization & Isolated Networking

**December 31, 2026 – January 2, 2027 | Personal cybersecurity laboratory**

Phase 4 expanded the existing hardened Ubuntu physical server into a KVM/QEMU virtualization platform with dedicated VM storage and an isolated virtual network. The objective was to deploy two Linux test guests, verify internal communication and external containment, and validate the security monitoring controls established in Phases 1–3. Ubuntu remained the bare-metal operating system; Proxmox was not deployed.

## Results at a glance

| Measure | Observed result |
|---|---|
| Physical host | Ubuntu 26.04.1 LTS; Intel Xeon E5530; 16 logical CPUs; 50 GiB RAM |
| Hardware acceleration | Intel VT-x; KVM device available; 12 host-validation passes, 2 warnings |
| Hypervisor | QEMU 10.2.1; libvirt 12.0.0 |
| Dedicated storage | Persistent ext4 mount; 392.65 GiB pool capacity; approximately 373 GiB available to budget before deployment |
| Virtual network | Persistent isolated libvirt network; DHCP; no external forwarding configured |
| Installation media | Ubuntu Server 24.04.5 LTS; SHA-256 and Ubuntu signing-key verification passed |
| Guest deployment | Two persistent Ubuntu Server guests; 2 vCPU, 2 GiB RAM and 20 GiB QCOW2 disk each |
| Guest identity | Separate hostnames, machine ID hashes, DHCP addresses and virtual disks |
| Internal connectivity | Operator-reported successful HTTP request between guests on TCP 8080; test service subsequently removed |
| External containment | IPv4 TCP attempts failed, including with a temporary guest default route; two rejection packets observed on host |
| Host services | SSH and SMTP timed out from guest; DNS/TCP and DNS/UDP communication worked; tested external DNS query refused |
| IPv6 | Guest link-local addressing; no default route; host forwarding disabled; INPUT/FORWARD default DROP |
| Host security | SSH key-only effective authentication, UFW active, Auditd enabled, 10 rules loaded; zero lost events/backlog at check |
| File integrity | Targeted QCOW2 exclusion validated; ISO retained; candidate AIDE baseline activated with verified rollback backup |
| AIDE performance | Initial scan interrupted after >35 min; subsequent completed scans 23m 21s and 19m 37s |
| Monitoring | Three Phase 3 Python collectors executed successfully; no automation schedule identified for custom collectors |
| Lynis | 66/100 versus 67/100 before virtualization; 266 tests, 3 warnings, 46 suggestions |

## Architecture

```mermaid
flowchart TB
    M["Trusted management client"] -->|"Key-based SSH"| H["Hardened Ubuntu physical host"]
    H --> K["KVM / QEMU / libvirt"]
    H --> S["Auditd / AIDE / UFW / Lynis / Python collectors"]
    K --> P["Dedicated QCOW2 storage pool"]
    K --> N["Isolated lab bridge — DHCP / DNS"]
    K --> D["Default NAT network — retained, separate"]
    N --> A["delorean-test01 — Ubuntu"]
    N --> B["delorean-test02 — Ubuntu"]
    A <-->|"Temporary HTTP test on TCP 8080"| B
    N -.- X["External forwarding rejected (tested IPv4)"]
    D -.-> Y["External network via NAT — not used by test VMs"]
```

Solid lines depict demonstrated components and logical relationships. Dotted lines describe the separate NAT path or tested containment boundary, not a guarantee of complete isolation. Guests retain limited host-side DHCP/DNS access. The test HTTP service was stopped after validation.

## Documentation

- [Phase 4 build overview](docs/phase-04-virtualization/README.md)
- [01 — Hardware and hypervisor](docs/phase-04-virtualization/01-hypervisor.md)
- [02 — Dedicated storage and isolated networking](docs/phase-04-virtualization/02-storage-network.md)
- [03 — Installation media, VM deployment and cloning](docs/phase-04-virtualization/03-vm-deployment.md)
- [04 — Connectivity and containment validation](docs/phase-04-virtualization/04-connectivity.md)
- [05 — AIDE performance and baseline remediation](docs/phase-04-virtualization/05-aide-remediation.md)
- [06 — Host security regression and outstanding risks](docs/phase-04-virtualization/06-validation-and-risks.md)
- [07 — Operations and rollback procedures](docs/phase-04-virtualization/07-operations-rollback.md)
- [Evidence index and screenshot placeholders (01–59)](evidence/phase-04/README.md)
- [Reconstructed configuration examples](config/README.md)

## Evidence standard

**Observed** — supported by screenshot output discussed during the project. **Operator-reported** — confirmed by the operator without a retained screenshot showing that result. **Planned / unverified** — deferred, only partially tested or not independently confirmed. This is retrospective documentation, not direct access to the physical server. No raw logs, credentials, machine IDs, physical LAN addresses or actual baseline databases are included.

Phase 4 is complete for its demonstrated virtualization and regression-testing scope. It is not a certification of complete containment or host integrity. In particular, a fresh check against the activated AIDE baseline is pending, not every integrity difference was individually reviewed, and broader UDP/IPv6 and NAT-path restrictions remain to be validated before offensive testing.

## Skills demonstrated

- Linux hypervisor administration and KVM acceleration validation
- QCOW2 sparse storage, libvirt and persistent virtual networks
- Cryptographically verified installation media
- Headless virtual machine provisioning and cloning
- Network segmentation, routing, firewall inspection and controlled connectivity tests
- File integrity performance diagnosis, targeted exclusions and baseline lifecycle
- Linux security regression testing and risk documentation

## Next phase

Build the next enterprise lab components on the validated virtualization foundation: identity services, Windows and Linux endpoints, and centralized security monitoring. Exact sequencing remains subject to the project roadmap. Complete the open containment checks before attack simulations; Windows 11 compatibility on the older processor and resource allocation need separate validation.

## Repository usage

This is a standalone Phase 4 README. Keep Phases 1–3 separate. Extract the ZIP, add your own reviewed evidence to the [evidence directory](evidence/phase-04/README.md), and commit only after checking the filenames and redactions. No screenshots have been fabricated or bundled. Nothing has been published.
