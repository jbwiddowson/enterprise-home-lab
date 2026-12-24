# 05 — Case study: diagnosing and patching AIDE cache growth

## Executive summary

An investigation into reported LVM device-link removals revealed a separate reproducible configuration-cache defect. The affected Ubuntu package was aide-common 0.19.2-3. A one-line shell portability correction restored cache size to 846 bytes and prevented growth across a repeated cache-generation test. The original device-link issue persisted, so it is not attributed to this defect.

This is a locally diagnosed software defect, not a claim of discovering a new CVE or previously unknown vulnerability.

## Investigation

1. Confirmed storage volumes and device links were present, including when listed as _aide.
2. Examined dynamically generated LVM rules and the separate privileged cache-building service.
3. Observed cache size grow from 846 bytes to ~2.5 KB and contain repeated definition blocks.
4. Read the installed buildcache and 10_aide_lvm_needsroot scripts. The builder used a temporary file and replaced the cache; it was not simply using a direct append operation.
5. Identified a root-user check using the Bash-specific EUID variable in a script invoked with /bin/sh.
6. Tested the shell assumption independently:

```bash
sudo sh -c 'echo "EUID=$EUID"; id -u'
```

Observed EUID empty while id -u returned 0. In that shell, an empty value incorrectly satisfies the "not root" comparison, providing a plausible explanation for re-inclusion of prior cache definitions.

A previous conversation identified a possible Debian bug reference (#1153270) and a later package changelog. That exact external ticket/changelog has not been independently verified in this documentation pass; confirm the upstream reference before claiming a maintainer-confirmed match or fixed release in public material.

## Controlled change

The installed package version was confirmed and the local repository candidate did not show a newer version at the time checked. Rather than install a different distribution's package, the operator chose a minimal local workaround.

```bash
sudo cp -a /etc/aide/aide.conf.d/10_aide_lvm_needsroot /var/log/delorean-audits/10_aide_lvm_needsroot.original
sudo sha256sum /etc/aide/aide.conf.d/10_aide_lvm_needsroot /var/log/delorean-audits/10_aide_lvm_needsroot.original
sudo nano /etc/aide/aide.conf.d/10_aide_lvm_needsroot
```

Exact logical change, verified by diff:

```diff
- if [ "$EUID" != "0" ]; then
+ if [ "$(id -u)" != "0" ]; then
```

```bash
sudo diff -u /var/log/delorean-audits/10_aide_lvm_needsroot.original /etc/aide/aide.conf.d/10_aide_lvm_needsroot
sudo sh -n /etc/aide/aide.conf.d/10_aide_lvm_needsroot
sudo systemctl start dailyaidecheck-buildcache.service
sudo ls -lh /var/lib/aide/10_aide_rootrules_cache
```

After the buildcache service's start limit permitted another run, the operator repeated the final two commands.

## Results

| Check | Outcome |
|---|---|
| Backup integrity | Original and archive SHA-256 matched |
| Diff scope | One intended line |
| Shell syntax | Passed |
| Pre-patch cache | ~2.5 KB, three repeated definition blocks |
| Fresh post-patch cache | 846 bytes |
| Repeated cache generation | 846 bytes again with fresh timestamp |
| Full post-patch AIDE scan | Completed; no scan errors reported |
| Device-link discrepancy | Still reported; unresolved |

Approximate size comparison is rounded; precise pre-patch byte count was not recorded in the project summary. Repeated test verified observed behavior, not long-term correctness across every configuration.

## Rollback and maintenance

Use the verified preserved original file only if it corresponds to the current installed version. Stop initiating integrity scans and confirm none is in progress; restore the original with cp -a, syntax-check and regenerate the cache, then verify service behavior. See [operations](07-operations.md). Restoring the original intentionally reintroduces the observed bug on that version.

Check for a vendor fix after package updates, review any conffile merge prompts, compare the current script against the patch, and remove the workaround when an official correction is confirmed. Do not hold back security updates merely to keep the local modification.

## Interview narrative

A monitoring anomaly led to source-level investigation, a testable hypothesis, a low-scope change with rollback, and reproducible validation. The investigation deliberately kept two issues separate rather than overstating causality. This illustrates system administration, shell portability, security engineering, change control, and evidence-based troubleshooting.

E16–E19 in the 
[Cache Growth](../../evidence/16-cache-growth.png)
[Shell Reproduction](../../evidence/17-shell-reproduction.png)
[Patch Difference](../../evidence/18-patch-diff.png)
[Patch-Validation](../../evidence/19-patch-validation.png)
