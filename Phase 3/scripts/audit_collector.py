import subprocess

AUDIT_KEYS = ["identity", "privilege", "ssh_config", "firewall_config", "audit_config"]


def collect_audit_logs():
    for key in AUDIT_KEYS:
        result = subprocess.run(
            ["ausearch", "-k", key, "-ts", "recent", "-i"],
            capture_output=True, text=True
        )
        if result.returncode == 0:
            print(f"[AUDIT] Category: {key}")
            print(result.stdout)
        elif result.returncode == 1 and "<no matches>" in (result.stdout + result.stderr):
            print(f"[INFO] No recent events: {key}")
        else:
            print(f"[ERROR] {key}: {result.stderr.strip()}")


if __name__ == "__main__":
    collect_audit_logs()
