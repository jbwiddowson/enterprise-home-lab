# 01 — Hardware and hypervisor

## Observed preflight

Intel Xeon E5530 @ 2.40 GHz, 16 logical CPUs, VT-x, 50 GiB RAM (49 GiB available at preflight), 8 GiB swap. Kernel modules kvm and kvm_intel loaded; /dev/kvm present with root:kvm ownership. VM directory was already mounted.

```bash
hostname
lscpu
grep -Ec '(vmx|svm)' /proc/cpuinfo
free -h
lsmod | grep kvm
ls -l /dev/kvm
findmnt /srv/delorean/vms
```

## Package resolution

The initial install attempt specifying qemu-kvm failed because that package had no installation candidate in the configured Ubuntu 26.04.1 repositories. APT policy showed qemu-system-x86 available. No repository modifications were required.

```bash
sudo apt update
apt-cache policy qemu-kvm qemu-system-x86 libvirt-daemon-system libvirt-clients virtinst cpu-checker
sudo apt install qemu-system-x86 libvirt-daemon-system libvirt-clients virtinst cpu-checker
sudo kvm-ok
qemu-system-x86_64 --version
virsh --version
sudo virt-host-validate qemu
```

Observed QEMU 10.2.1, libvirt 12.0.0, 12 passes, 2 warnings, no failures. IOMMU and secure guest support warnings were retained as limitations; PCI passthrough and confidential computing were outside scope. No BIOS changes were performed.

## Services and permissions

```bash
systemctl list-units --all 'libvirtd*' 'virtqemud*' 'virtnetworkd*'
sudo virsh -c qemu:///system list --all
sudo virsh -c qemu:///system net-list --all
id
sudo ufw status verbose
```

Monolithic libvirtd active; modular virtqemud socket not found was consistent with that deployment. System-level hypervisor connection passed. UFW remained active with incoming and routed deny, outgoing allow. Later privileged group review found existing operator membership in sudo and libvirt, and libvirt-qemu in kvm. No additional group membership was required by the deployment procedure. Libvirt membership is effectively highly privileged and should remain restricted.

[Hardware](../../evidence/phase-04/04-01-hardware-virtualization.PNG)
[Preinstallation](../../evidence/phase-04/04-02-preinstallation-validation.PNG)
[Availability](../../evidence/phase-04/04-03-package-availability-resolution.PNG)
[Service Permissions](../../evidence/phase-04/04-04-service-permission-validation.PNG)