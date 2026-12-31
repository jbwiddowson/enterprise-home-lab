import re
from pathlib import Path

LOG_PATH = Path("/var/log/aide/aide.log")

try:
    report = LOG_PATH.read_text(errors="replace")
except OSError as error:
    print(f"[ERROR] Unable to read AIDE report: {error}")
    raise SystemExit(1)

patterns = {
    "exit_code": r"exit code\s+(\d+)",
    "total": r"Total number of entries:\s*(\d+)",
    "added": r"Added entries:\s*(\d+)",
    "removed": r"Removed entries:\s*(\d+)",
    "changed": r"Changed entries:\s*(\d+)"
}
results = {}
for key, pattern in patterns.items():
    match = re.search(pattern, report, re.IGNORECASE)
    results[key] = int(match.group(1)) if match else None

print("[AIDE] File Integrity Monitoring Report")
print("-" * 40)
for key, value in results.items():
    print(f"{key}: {value}")

exit_code = results["exit_code"]
if exit_code is None:
    print("[ERROR] Unable to determine AIDE exit code")
elif exit_code == 0:
    print("[INFO] No integrity differences detected")
elif 1 <= exit_code <= 7:
    print("[ALERT] File integrity differences detected")
else:
    print("[ERROR] AIDE reported an execution error")


def classify_file(path, change):
    critical_files = (
        "/etc/passwd", "/etc/shadow", "/etc/group",
        "/etc/gshadow", "/etc/sudoers"
    )
    high_risk_paths = (
        "/etc/ssh/", "/etc/sudoers.d/", "/etc/audit/",
        "/etc/ufw/", "/etc/aide/"
    )
    if path in critical_files:
        return "CRITICAL"
    if path.startswith(high_risk_paths):
        return "HIGH"
    if change == "Removed" and path.startswith("/var/log/"):
        return "HIGH"
    if path.startswith(("/var/log/", "/run/")):
        return "INFO"
    if path in (
        str(Path.home() / ".bash_history"),
        "/var/lib/landscape/landscape-sysinfo.cache",
        "/var/lib/update-notifier/fsck-at-reboot"
    ):
        return "INFO"
    return "MEDIUM"


print("\n[AIDE] File Change Classification")
print("-" * 40)
change = None
for line in report.splitlines():
    if line.strip() in ("Added entries:", "Removed entries:", "Changed entries:"):
        change = line.split()[0]
        continue
    if line.startswith("Detailed information"):
        break
    match = re.match(r"^[fdlbcps][^:]*:\s*(/.*)$", line)
    if match and change:
        path = match.group(1).strip()
        severity = classify_file(path, change)
        print(f"[{severity}] [{change}] {path}")
