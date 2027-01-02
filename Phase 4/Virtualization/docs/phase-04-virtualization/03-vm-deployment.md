# 03 — Installation media, deployment and cloning

## Installation integrity

Host had no ISO in the searched directories and about 81 GiB root capacity available. A separate /srv/delorean/isos directory was created. Ubuntu Server 24.04.5 LTS AMD64 was selected for the test guest. Official release listing was checked prior to download.

```bash
sudo mkdir -p /srv/delorean/isos
sudo chmod 755 /srv/delorean/isos
cd /srv/delorean/isos
sudo wget https://releases.ubuntu.com/24.04/ubuntu-24.04.5-live-server-amd64.iso
sudo wget https://releases.ubuntu.com/24.04/SHA256SUMS
sudo wget https://releases.ubuntu.com/24.04/SHA256SUMS.gpg
gpgv --keyring /usr/share/keyrings/ubuntu-archive-keyring.gpg SHA256SUMS.gpg SHA256SUMS
grep 'ubuntu-24.04.5-live-server-amd64.iso$' SHA256SUMS | sha256sum -c -
```

Observed SHA-256 OK and good signature from Ubuntu CD Image Automatic Signing Key (2012). Signature authentication and checksum comparison are distinct checks. ISO roughly 3.8 GiB; kept under AIDE monitoring.

## First guest

```bash
sudo virt-install \
  --connect qemu:///system \
  --name delorean-test01 \
  --memory 2048 --vcpus 2 --cpu host-passthrough \
  --disk pool=delorean-vms,size=20,format=qcow2,bus=virtio \
  --network network=delorean-lab,model=virtio \
  --os-variant ubuntu24.04 \
  --location /srv/delorean/isos/ubuntu-24.04.5-live-server-amd64.iso,kernel=casper/vmlinuz,initrd=casper/initrd \
  --graphics none --console pty,target_type=serial \
  --extra-args "console=ttyS0,115200n8"
```

Installation was headless via serial console; minimized Ubuntu, offline continuation, 20 GiB virtual disk with LVM, no LUKS, no SSH server, Ubuntu Pro or additional snaps. A dedicated guest account was configured. Login and KVM detection succeeded. Guest kernel 6.8.0-139-generic observed; DHCP assigned a lab IP despite offline installation. 2.19 GiB initial disk allocation was observed; installed OS had a 10 GiB root logical volume. Security label enforcing, persistent configuration, guest autostart disabled, ISO detached.

## Second guest

The first guest was gracefully shut down before cloning. Cloning produced a separate disk and virtual MAC. At that checkpoint, combined virtual capacity was 40 GiB and combined allocated storage approximately 4.40 GiB.

```bash
sudo virsh shutdown delorean-test01
sudo virsh list --all
sudo virt-clone --connect qemu:///system --original delorean-test01 \
  --name delorean-test02 --file /srv/delorean/vms/delorean-test02.qcow2
sudo virsh domiflist delorean-test02
sudo virsh domblklist delorean-test02
```

Start ONLY the clone while original is off; enter its console. Confirm host-side domain selection and guest user, hostname and KVM detection before modifying identity. Within the intended clone only:
```bash
sudo hostnamectl set-hostname delorean-test02
sudo sed -i 's/delorean-test01/delorean-test02/g' /etc/hosts
if [ "$(systemd-detect-virt)" = kvm ] && [ "$(hostname)" = delorean-test02 ]; then
    sudo truncate -s 0 /etc/machine-id
else
    echo "STOP: incorrect environment"
fi
```
Reboot the clone only after verifying the condition succeeded. Then compare hostname, machine ID hash and IPv4 address in both guests. Observed distinct values and successful concurrent operation. Do not publish actual IDs or hashes. The clone copied credentials and other guest state; rotate credentials and regenerate any other cloned identities before using the guest for separate security roles.

[VM Deployment Preconfiguration](../../evidence/phase-04/04-12_vm_deployment_preconfiguration.PNG)
[Integrity Validation](../../evidence/phase-04/04-13_iso_integrity_validation.PNG)
[Signature Validation](../../evidence/phase-04/04-14_iso_signature_validation.PNG)
[First VM Deployment](../../evidence/phase-04/04-15_first_vm_deployment.PNG.png)
[First VM Installation](../../evidence/phase-04/04-16_first_vm_installation_validation.PNG)
[Guest Configuration](../../evidence/phase-04/04-17_guest_configuration_validation.PNG)
[VM Infrastructure](../../evidence/phase-04/04-22_vm_infrastructure_validation.PNG)
[Clone Preparation](../../evidence/phase-04/04-29_vm_clone_preparation.PNG.png)
[Cloned VM](../../evidence/phase-04/04-30_vm_clone_validation.PNG)
[Cloned VM Identity](../../evidence/phase-04/04-31_cloned_vm_identity_validation.PNG)
[Identity Comparison](../../evidence/phase-04/04-32_guest_identity_comparison.PNG)
[VM Identity](../../evidence/phase-04/04-35_unique_vm_identity_validation.PNG)