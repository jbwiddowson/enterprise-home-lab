# 03 — Physical disk health and SMART monitoring

The single legacy SATA disk was assessed before assigning 400 GiB to virtual-machine storage.

## Installation and diagnostics

```bash
command -v smartctl
sudo apt install smartmontools
smartctl --version
sudo smartctl -H /dev/sda
sudo smartctl -a /dev/sda
sudo smartctl -t short /dev/sda
# Wait for the reported completion time before retrieving the log.
sudo smartctl -l selftest /dev/sda
```

The screenshots show smartctl 7.5 and an approximately 1 TB, 7200 RPM Seagate enterprise SATA HDD. Unique hardware identifiers have intentionally been omitted.

| Attribute | Observed | Assessment |
|---|---:|---|
| Overall SMART result | PASSED | Vendor threshold check passed; not a guarantee |
| Short self-test | Completed without error, 0% remaining | Observed active diagnostic success |
| Power_On_Hours | 55,828 (~6.37 powered-on years) | Significant age-related exposure |
| Reallocated_Sector_Ct | 1 | Establish baseline and watch for growth |
| Current_Pending_Sector | 0 | No pending sectors reported |
| Offline_Uncorrectable | 0 | No offline uncorrectable sectors reported |
| UDMA_CRC_Error_Count | 0 | No CRC errors reported by this attribute |
| Temperature_Celsius | 32 °C | Point-in-time measurement |
| Command_Timeout | Raw value 52 | Nonzero, investigate trend/context; vendor-specific, not necessarily 52 discrete incidents |
| SMART error log | No errors logged | No recorded error in observed log; limited coverage |

Seagate raw read/seek attributes are vendor-specific and do not directly equate to a simple count of failed reads. Use normalized values, thresholds, tests, error logs and trends together. The drive's extended self-test estimated 167 minutes; not performed in the documented phase.

## Daemon validation

```bash
systemctl status smartmontools --no-pager
sudo grep -Ev '^[[:space:]]*(#|$)' /etc/smartd.conf
```

Observed: loaded, enabled, active; one ATA/SATA device discovered and monitored, next scheduled check printed. Memory use at inspection was approximately 1.5 MiB. The default configuration was retained; no custom scheduled self-test or alert delivery was established.

```text
DEVICESCAN -d removable -n standby -m root -M exec /usr/share/smartmontools/smartd-runner
```

- DEVICESCAN discovers devices.
- removable permits devices not present at startup.
- standby avoids waking a standby drive during routine checks, subject to daemon behavior.
- root is the notification recipient; a runner is invoked for warning handling.

The notification path was configured by the installed package, but actual mail/alert delivery was not tested. Do not confuse a running daemon with a validated alerting pipeline.

## Operations

Trend sector counts, pending/uncorrectable values, error logs, temperature and timeout indicators. Arrange a maintenance window for an extended self-test and confirm completion. If new unreadable sectors or repeated errors appear, prioritize verified backups and disk replacement over further stress. Plan independent storage and a UPS for resilience.

Evidence: [P2-07, P2-08, P2-09, P2-20](../../evidence/phase-02/README.md).
