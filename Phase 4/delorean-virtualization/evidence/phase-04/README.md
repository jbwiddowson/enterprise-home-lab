# Phase 4 — Evidence Index

This index documents 59 evidence entries collected throughout the
virtualization deployment, network isolation testing, and host security
regression validation.

All published screenshots should be reviewed and sanitized to protect
sensitive system information.

| # | Evidence Filename | Description |
|---:|---|---|
| 01 | `04-01-hardware-virtualization.png` | Hardware virtualization and resources |
| 02 | `04-02-preinstallation-validation.png` | Kernel modules, device and packages |
| 03 | `04-03-package-availability-resolution.png` | Virtualization package availability and resolution |
| 04 | `04-04-service-permission-validation.png` | Libvirt services, system connection and UFW |
| 05 | `04-05-storage-preconfiguration.png` | Existing mount and permissions |
| 06 | `04-06_storage_pool_validation.png` | Persistent storage pool, capacity and XML |
| 07 | `04-07_network_preconfiguration.png` | Default NAT network, routes and firewall |
| 08 | `04-08_network_isolation_validation.webp` | Isolated bridge and network configuration |
| 09 | `04-09_firewall_isolation_validation.PNG` | Libvirt forwarding rules |
| 10 | `04-10-host-network-security-validation.webp` | Host listeners and IPv6 security policies |
| 11 | `04-11_lab_host_access_validation.png` | Lab network INPUT rules |
| 12 | `04-12_vm_deployment_preconfiguration.png` | Host capabilities, storage and installation media |
| 13 | `04-13_iso_integrity_validation.png` | ISO download and SHA-256 verification |
| 14 | `04-14_iso_signature_validation.PNG` | Ubuntu digital signature verification |
| 15 | `04-15_first_vm_deployment.png` | Initial virtual machine boot |
| 16 | `04-16_first_vm_installation_validation.png` | Guest installation and authentication |
| 17 | `04-17_guest_configuration_validation.png` | Guest resources, DHCP and routing |
| 18 | `04-18_guest_network_isolation_testing.png` | Routing and external connectivity testing |
| 19 | `04-19_firewall_containment_testing.png` | Temporary default route and containment testing |
| 20 | `04-20_host_protection_validation.png` | Host SSH and DNS accessibility testing |
| 21 | `04-21_firewall_counter_validation.png` | Firewall rejection counters |
| 22 | `04-22_vm_infrastructure_validation.webp` | VM storage, networking and resource allocation |
| 23 | `04-23_host_service_exposure_validation.webp` | Host service exposure and firewall review |
| 24 | `04-24_host_listening_port_inventory.png` | TCP and UDP listening port inventory |
| 25 | `04-25_smtp_access_validation.png` | Host SMTP accessibility testing |
| 26 | `04-26_ipv6_dns_configuration_validation.webp` | IPv6, DNS and Python environment validation |
| 27 | `04-27_udp_dns_validation.png` | UDP DNS response validation |
| 28 | `04-28_udp_ipv6_firewall_validation.png` | IPv6 firewall chains and default policies |
| 29 | `04-29_vm_clone_preparation.png` | VM cloning preparation |
| 30 | `04-30_vm_clone_validation.png` | Cloned VM disk and network configuration |
| 31 | `04-31_cloned_vm_identity_validation.webp` | Cloned guest identity configuration |
| 32 | `04-32_guest_identity_comparison.PNG` | Original guest identity comparison |
| 33 | `04-33_guest_to_guest_connectivity.png` | Internal HTTP connectivity test setup |
| 34 | `04-34_connectivity_test_cleanup.png` | Temporary HTTP service and file cleanup |
| 35 | `04-35_unique_vm_identity_validation.png` | Unique guest identities and IP addresses |
| 36 | `04-36_host_security_service_validation.webp` | SSH, Auditd, UFW and auditing status |
| 37 | `04-37_ssh_hardening_validation.png` | Effective SSH hardening configuration |
| 38 | `04-38_ssh_authentication_methods.png` | SSH authentication method restrictions |
| 39 | `04-39_system_timer_validation.png` | Scheduled tasks and systemd health |
| 40 | `04-40_aide_virtual_disk_scan_investigation.png` | AIDE performance and virtual disk investigation |
| 41 | `04-41_aide_vm_exclusion_validation.png` | AIDE virtual disk exclusion validation |
| 42 | `04-42_aide_post_remediation_scan.png` | Completed post-remediation AIDE scan |
| 43 | `04-43_aide_integrity_scan_summary.png` | AIDE integrity findings and execution results |
| 44 | `04-44_aide_integrity_change_review.png` | Review of removed and modified entries |
| 45 | `04-45_privileged_account_package_validation.webp` | Privileged account and package integrity review |
| 46 | `04-46_aide_critical_configuration_review.png` | Critical virtualization configuration review |
| 47 | `04-47_sensitive_file_integrity_validation.png` | Targeted sensitive file integrity verification |
| 48 | `04-48_aide_baseline_backup_validation.png` | Original AIDE baseline backup verification |
| 49 | `04-49_aide_candidate_baseline_validation.png` | Candidate AIDE database verification |
| 50 | `04-50_aide_baseline_activation.png` | Updated baseline activation and rollback verification |
| 51 | `04-51_monitoring_collector_discovery.png` | Existing security monitoring collector discovery |
| 52 | `04-52_monitoring_environment_validation.png` | Python monitoring environment validation |
| 53 | `04-53_collector_source_validation.png` | Collector source and syntax validation |
| 54 | `04-54_ssh_audit_collector_validation.webp` | SSH and Auditd collector execution |
| 55 | `04-55_aide_collector_validation.png` | AIDE report collection and classification |
| 56 | `04-56_audit_rule_regression_validation.png` | Loaded Auditd security rules |
| 57 | `04-57_post_virtualization_lynis_audit.png` | Post-virtualization Lynis security audit |
| 58 | `04-58_lynis_warning_review.png` | Lynis warnings and recommendations |
| 59 | `04-59_virtual_interface_warning_validation.PNG` | Virtual network interface and warning validation |

## Validation Notes

- Evidence 33 documents the internal connectivity test setup.
  Successful guest-to-guest communication was operator-confirmed.
- Evidence 42 confirms scan completion; detailed integrity findings
  are documented in Evidence 43.
- Evidence 49 documents candidate database metadata and checksums.
  Successful database readability was operator-confirmed.
- Network isolation findings apply to the tested configurations,
  destinations and protocols.
- Outstanding security risks and deferred validation are documented
  in the Phase 4 security regression report.

## Evidence Handling

Sensitive identifiers, credentials, private network information,
raw security logs and integrity databases are excluded from public
documentation.
