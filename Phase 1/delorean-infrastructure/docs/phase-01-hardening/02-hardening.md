# 02 — System hardening and network remediation

## Goals

Reduce attack surface, protect administrative access and preserve availability. Changes were staged, inspected and tested rather than applying every possible benchmark recommendation.

## SSH

Initial settings: password authentication enabled, root login prohibit-password, public-key authentication enabled, maximum authentication attempts six.

An Ed25519 key pair was generated on a trusted Windows workstation with a passphrase. Only the public key was authorized on the host. Private keys remain on their originating clients; additional computers should use separate keys under the same administrative account if needed. No screenshots of key generation or key material are included.

A drop-in configuration was used instead of altering cloud-init's original file. The main sshd configuration included the drop-in directory before conflicting values. See [SSH example](../../evidence/05-ssh-hardening.PNG).

```bash
sudo sshd -t
sudo sshd -T | grep -E '^(pubkeyauthentication|passwordauthentication|kbdinteractiveauthentication|permitrootlogin|permitemptypasswords|maxauthtries) '
sudo systemctl reload ssh
```

A new connection from the Windows client successfully authenticated after reload. A connection without a public key was denied. An apparent authentication failure was traced via SSH journal entries to an attempted connection from inside the server itself (the private key was on Windows). Source-address/log correlation resolved the confusion. Per-client fingerprints should be compared with a trusted console before accepting an unfamiliar host key.

Keep an existing working session and a trusted console/BMC recovery path open when changing SSH. Verify all intended clients before requiring keys. Direct root login was configured off; a separate root-login negative test was not documented.

## Host firewall (UFW)

The target policy was deny incoming, allow outgoing, permit TCP/22 from the authorized local IPv4 subnet only; IPv6 filtering enabled. No actual subnet is disclosed.

```bash
sudo ufw default deny incoming
sudo ufw default allow outgoing
# Replace ADMIN_IPV4_CIDR with your verified management subnet before running.
sudo ufw allow from ADMIN_IPV4_CIDR to any port 22 proto tcp
grep '^IPV6=' /etc/default/ufw
sudo ufw show added
sudo ufw enable
sudo ufw status verbose
```

Operator confirmed continued access and firewall operation after reboot. External IPv4/IPv6 reachability, router policy and denial from an unauthorized network have not been tested. The subnet-based allow rule is broader than a single workstation and can be tightened when addresses are stable. 

## Patch management

APT was used to refresh repositories, review and apply updates, reboot when required, and validate services.

```bash
sudo apt update
apt list --upgradable
sudo apt upgrade
test -f /var/run/reboot-required && cat /var/run/reboot-required
# Reboot only after checking access and active workloads.
sudo reboot
# After reconnecting:
uname -r
systemctl --failed
apt list --upgradable
```

Kernel 7.0.0-56-generic, zero failed services and no pending packages were observed at one checkpoint. A later Lynis audit revealed six available glibc security updates. The operator applied updates and the final vulnerable-package warning cleared. This demonstrates why patch management is continuous. Exact final kernel and package versions should be recaptured if needed for a publication claim.

## Service and privilege reduction

| Component | Decision and rationale | Validation strength |
|---|---|---|
| ModemManager | Disabled; no cellular modem workload | Absent from later enabled-service inventory |
| multipathd socket/service | Disabled after empty multipath listing and normal disk hierarchy | Both inactive; mount and capacity checks passed |
| UPower | Left unchanged; inactive/disabled | Initial status |
| VMware guest utilities (open-vm-tools, vgauth) | Disable proposed after physical host detection | Operator reported inactive; post-disable state not captured |
| open-iscsi | Retained for future storage review | Inactive reported |
| LXD installer socket / admin group | Disable socket and remove unnecessary group membership | Change instructed; final fresh-session group output not retained |
| Core services | Retain SSH, AppArmor, logging, time sync, updates, LVM monitoring | Based on role and dependencies |

Method: establish business purpose, inspect service status and reverse dependencies, consult local documentation, make a reversible change, and validate required functionality. Dependencies declared by systemd are not exhaustive.

## Network startup incident

**Observed symptom:** systemd-networkd-wait-online.service failed after 120 seconds at boot.

**Evidence:** the active Ethernet port was routable/configured; the unused port had no carrier and was still configuring. Netplan configured both as required.

**Change:** mark only the unused port optional using a separate override, while retaining the network-online service. See [Netplan example](../../configs/examples/99-optional-interface.yaml).

```bash
sudo chmod 600 /etc/netplan/99-optional-interface.yaml
sudo netplan generate
sudo netplan try
# Confirm only after SSH and required network connectivity are verified.
```

**Post-reboot result:** successful network-online exit, approximately two-second wait instead of 120-second timeout (~98.3% reduction in observed wait). Linux startup reported 19.878 seconds. These are different metrics; no total boot-time reduction is claimed without a comparable pre-change measurement.

E05–E08 in the 
[SSH](../../evidence/05-ssh-hardening.PNG)
[Firewall](../../evidence/06-firewall.PNG)
[Failure](../../evidence/07-network-failure.png)
[Recovered](../../evidence/08-network-recovery.png).

