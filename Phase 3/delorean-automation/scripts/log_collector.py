import json
import subprocess


def collect_ssh_logs():
    result = subprocess.run(
        ["journalctl", "-u", "ssh", "--since", "24 hours ago",
         "-o", "json", "--no-pager", "-n", "20"],
        capture_output=True, text=True, check=True
    )
    for line in result.stdout.splitlines():
        event = json.loads(line)
        message = event.get("MESSAGE", "")
        if any(pattern in message.lower() for pattern in [
            "failed password", "failed publickey", "invalid user",
            "authentication failure"
        ]):
            print(f"[ALERT] {message}")
        else:
            print(f"[INFO] {message}")


if __name__ == "__main__":
    collect_ssh_logs()
