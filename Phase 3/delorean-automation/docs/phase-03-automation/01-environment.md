# 01 — Environment preparation and isolation

## Baseline checks

```bash
python3 --version
df -h
free -h
sudo systemctl is-active auditd
sudo ufw status
sudo journalctl -u ssh --since "24 hours ago" --no-pager -n 20
```

Python 3.14.4, approximately 82 GiB free root storage and 373 GiB free VM storage, 50 GiB total memory and 49 GiB available were reported. Auditd and UFW were active and SSH journal events were visible. Redacted rule and event details were not independently verified.

## Project setup

The virtual environment module was initially unavailable; the necessary Ubuntu venv support was installed before creation.

```bash
sudo apt update
sudo apt install python3-venv
mkdir -p ~/delorean/phase-03
cd ~/delorean/phase-03
python3 -m venv .venv
source .venv/bin/activate
mkdir -p scripts logs reports config tests
which python
python --version
python -m pip --version
```

Use the version-specific venv package if the default package does not match the installed interpreter. The executable and pip paths were observed inside the virtual environment; pip 25.1.1 was reported. The collectors use only the standard library.

## Exit / resume

```bash
deactivate
cd ~
pwd
# Exit the SSH session if finished:
exit
```

Resume after reconnecting with `cd ~/delorean/phase-03 && source .venv/bin/activate`. Leaving the venv or SSH session does not shut down the host.

 
[03-01 Environment Validation](../../evidence/phase-03/03-01-environment-validation.PNG)
[03-02 Python Environment](../../evidence/phase-03/03-02-python-evironment.PNG)
