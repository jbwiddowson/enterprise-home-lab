# Phase 4 evidence index

This index includes all 59 numbered evidence references. No screenshot bytes are included in this standalone documentation package. The filenames in the second column are the intended repository filenames from the project discussion, not a claim that every file already exists under that exact name. The last column identifies the corresponding uploaded filename from conversation metadata for reconciliation; some generic names have a different format or extension.

Add only the original, reviewed screenshots. Keep the actual extension and capitalization or update the evidence index after renaming. Do not simply relabel a WebP as PNG without converting. For filenames that were suggested but not confirmed, prefer the actual local filename. Redact physical LAN identifiers, account names, machine IDs and hashes, MACs, credentials and sensitive log details before publishing.

| # | Intended repository filename | Evidence scope | Conversation upload filename |
|---:|---|---|---|
| 01 | `04-01-hardware-virtualization.png` | Hardware virtualization and resources | `image(20261231-073914).webp` |
| 02 | `04-02-preinstallation-validation.png` | Kernel modules, device and packages | `image(20261231-074141).webp` |
| 03 | `04-03-package-availability-resolution.png` | Missing qemu-kvm candidate; available replacement | `image(20261231-074625).png` |
| 04 | `04-04-service-permission-validation.png` | Libvirt services, system connection, UFW | `Capture.PNG` |
| 05 | `04-05-storage-preconfiguration.png` | Existing mount and permissions | `image(20261231-080658).webp` |
| 06 | `04-06_storage_pool_validation.png` | Persistent pool, capacity, XML | `image(20261231-081421).webp` |
| 07 | `04-07_network_preconfiguration.png` | Default NAT network, routes and firewall | `network config.webp` |
| 08 | `04-08_network_isolation_validation.webp` | Isolated bridge and network XML | `04-08_network_isolation_validation.webp` |
| 09 | `04-09_firewall_isolation_validation.PNG` | Libvirt forwarding chains | `04-09_firewall_isolation_validation.PNG` |
| 10 | `04-10-host-network-security-validation.webp` | Host listener and IPv6 policy checks | `04-10-host-network-security-validation.webp` |
| 11 | `04-11_lab_host_access_validation.png` | Lab INPUT rules | `image(20261231-090113).png` |
| 12 | `04-12_vm_deployment_preconfiguration.png` | Host capabilities, storage and ISO discovery | `image(20261231-091437).webp` |
| 13 | `04-13_iso_integrity_validation.png` | Download and SHA-256 OK | `image(20261231-092323).png` |
| 14 | `04-14_iso_signature_validation.PNG` | Good Ubuntu signing-key signature | `04-14_iso_signature_validation.PNG` |
| 15 | `04-15_first_vm_deployment.png` | Serial installer boot | `image(20261231-093153).png` |
| 16 | `04-16_first_vm_installation_validation.png` | Guest login and installed OS | `image(20261231-103536).png` |
| 17 | `04-17_guest_configuration_validation.png` | KVM guest, resources, DHCP and routes | `image(20261231-104257).png` |
| 18 | `04-18_guest_network_isolation_testing.png` | Routing and external connection rejection | `image(20261231-104840).webp` |
| 19 | `04-19_firewall_containment_testing.png` | Temporary default route and failed external probes | `image(20261231-105608).png` |
| 20 | `04-20_host_protection_validation.png` | SSH timeout and DNS TCP connection | `image(20261231-110104).png` |
| 21 | `04-21_firewall_counter_validation.png` | Host rejection counter corroboration | `image(20261231-110831).png` |
| 22 | `04-22_vm_infrastructure_validation.webp` | VM disk, network, DHCP and resource allocation | `04-22_vm_infrastructure_validation.webp` |
| 23 | `04-23_host_service_exposure_validation.webp` | Replacement service/firewall review | `04-23_host_service_exposure_validation(1).webp` |
| 24 | `04-24_host_listening_port_inventory.png` | TCP and UDP port inventory | `image(20261231-112905).webp` |
| 25 | `04-25_smtp_access_validation.png` | Host SMTP timeout | `image(20261231-202232).webp` |
| 26 | `04-26_ipv6_dns_configuration_validation.webp` | IPv6 address/routes and Python availability | `26.webp` |
| 27 | `04-27_udp_dns_validation.png` | DNS UDP response RCODE 5 | `image(20261231-203116).png` |
| 28 | `04-28_udp_ipv6_firewall_validation.png` | Corrected IPv6 chains and default policies | `image(20261231-203659).png` |
| 29 | `04-29_vm_clone_preparation.png` | Clone utility and stopped source VM | `image(20261231-203756).png` |
| 30 | `04-30_vm_clone_validation.png` | Separate VM disk and MAC | `image(20261231-204912).png` |
| 31 | `04-31_cloned_vm_identity_validation.webp` | Cloned hostname and machine ID length | `04-31_cloned_vm_identity_validation.webp` |
| 32 | `04-32_guest_identity_comparison.PNG` | Original guest identity comparison checkpoint | `04-32_guest_identity_comparison.PNG` |
| 33 | `04-33_guest_to_guest_connectivity.png` | HTTP server and second VM console setup; success operator-reported | `image(20261231-215210).png` |
| 34 | `04-34_connectivity_test_cleanup.png` | HTTP server stopped and test directory removed | `image(20261231-220447).png` |
| 35 | `04-35_unique_vm_identity_validation.png` | Distinct guest identity hashes and addresses | `image(20261231-220555).png` |
| 36 | `04-36_host_security_service_validation.webp` | SSH, Auditd, UFW and audit status | `36.webp` |
| 37 | `04-37_ssh_hardening_validation.png` | Effective SSH hardening settings | `image(20261231-221829).png` |
| 38 | `04-38_ssh_authentication_methods.png` | Other SSH authentication methods disabled | `image(20261231-222008).png` |
| 39 | `04-39_system_timer_validation.png` | Timer inventory and no failed units | `image(20261231-222631).png` |
| 40 | `04-40_aide_virtual_disk_scan_investigation.png` | AIDE CPU, runtime and open QCOW2 file | `image(20261231-230502).png` |
| 41 | `04-41_aide_vm_exclusion_validation.png` | Corrected combined configuration/exclusion validation | `image(20261231-230950).png` |
| 42 | `04-42_aide_post_remediation_scan.png` | First completed optimized scan; no summary captured | `image(20261231-234602).png` |
| 43 | `04-43_aide_integrity_scan_summary.png` | Captured summary, runtime and exit status | `image(20270101-001419).png` |
| 44 | `04-44_aide_integrity_change_review.png` | Selected removed and changed entries | `image(20270101-183229).png` |
| 45 | `04-45_privileged_account_package_validation.webp` | UID 0, groups and dpkg verification | `image(20270101-183633).webp` |
| 46 | `04-46_aide_critical_configuration_review.png` | Virtualization configuration additions | `image(20270101-183818).png` |
| 47 | `04-47_sensitive_file_integrity_validation.png` | No matching output from targeted filter | `image(20270101-183940).png` |
| 48 | `04-48_aide_baseline_backup_validation.png` | Old baseline and backup matching hashes | `image(20270101-184319).png` |
| 49 | `04-49_aide_candidate_baseline_validation.png` | Candidate size and distinct checksum; readability operator-reported | `image(20270102-095501).png` |
| 50 | `04-50_aide_baseline_activation.png` | Active and rollback checksum verification | `image(20270102-095747).png` |
| 51 | `04-51_monitoring_collector_discovery.png` | Locate three Phase 3 collectors | `image(20270102-100001).png` |
| 52 | `04-52_monitoring_environment_validation.png` | Project structure and Python environment | `image(20270102-100255).png` |
| 53 | `04-53_collector_source_validation.png` | Collector syntax/source review | `image(20270102-100530).png` |
| 54 | `04-54_ssh_audit_collector_validation.webp` | SSH/Auditd collector execution and AIDE source; source upload is mislabeled 53 | `04-53_collector_source_validation.webp` |
| 55 | `04-55_aide_collector_validation.png` | AIDE collector parses existing report | `image(20270102-101420).png` |
| 56 | `04-56_audit_rule_regression_validation.png` | Ten loaded rules | `image(20270102-101535).png` |
| 57 | `04-57_post_virtualization_lynis_audit.png` | Hardening index 66 and audit summary | `image(20270102-102452).png` |
| 58 | `04-58_lynis_warning_review.png` | Three warnings and 46 suggestions | `image(20270102-102614).png` |
| 59 | `04-59_virtual_interface_warning_validation.PNG` | Both vnet interfaces mapped to intended guests | `04-59_virtual_interface_warning_validation.PNG` |

## Numbering and context notes

- The operator's early folder naming correction supersedes the original 01–08 sequence. The corrected package installation output (`image(20261231-075225).webp`) and failed install (`image(20261231-074512).png`) are supplementary to evidence 03–04 if retained; no new official number is assigned. The storage preconfiguration duplicate can be retained privately.
- Use the replacement screenshot for 23 and the corrected IPv6 output for 28. The original 28 upload was superseded.
- 33 shows setup, not the final HTTP response; the user reported successful internal communication and failed external TCP exit 1. If the success screenshot is unavailable, preserve that status as operator-reported and do not fabricate one.
- 41 is the combined AIDE exclusion evidence per the operator's correction. No extra numbered exclusion screenshot is required. AIDE source inspection and the ISO scan are supplementary evidence (`image(20261231-230759).png`, `image(20261231-232439).png`).
- 49 candidate readability exit 0 was operator-reported; 49's screenshot shows database metadata/checksums.
- The upload named 04-53_collector_source_validation.webp actually corresponds to the 54 live collector checkpoint in conversation order; review locally before renaming. 53's source review appears in the preceding generic upload.
- Raw logs, private account identifiers, AIDE reports/databases and unreviewed screenshots are not included. The 59 references are an evidence index, not an assertion that 59 final public-safe image files have been assembled.
