# 02 — Encrypted backups and cross-platform integrity validation

## Scope

Two dated recovery points were created: an initial pre-storage-change archive and an updated end-of-phase archive. These are **configuration and selected security-artifact backups**, not disk images, VM backups, or guaranteed bare-metal recovery media.

Included: /etc (including SSH configuration/host keys and sensitive system account material), /var/lib/aide, /var/log/delorean-audits, /var/log/audit (except its active audit.log), the operator's authorized_keys file, installed and manually installed package inventories. The updated archive additionally included /var/lib/smartmontools. LVM metadata was refreshed with vgcfgbackup.

Excluded: active Auditd log, full system filesystem, user home data beyond selected files, swap, VM images, Windows private SSH key and any dedicated backup of the boot partition. Live files can change while tar runs; this is not an atomic snapshot. The pre-change and updated archives are retained separately.

## Linux creation workflow

The commands below reconstruct the completed procedure, with a generalized timestamped name. Run on the authorized Ubuntu host in Bash. Use a new filename, secure passphrase, and enough free space. Do not put passwords/passphrases in commands, Git, chat or shell history.

```bash
umask 077
mkdir -p ~/delorean-backup
dpkg-query -W > ~/delorean-backup/package-inventory.txt
apt-mark showmanual > ~/delorean-backup/manual-packages.txt
sudo vgcfgbackup
export GPG_TTY="$(tty)"
sudo -v
backup="$HOME/delorean-backup/delorean-phase2-$(date +%F-%H%M%S).tar.gz.gpg"

sudo tar --acls --xattrs --numeric-owner \
  --exclude='var/log/audit/audit.log' \
  -czf - -C / \
  etc var/lib/aide var/log/delorean-audits var/log/audit var/lib/smartmontools \
  -C "$HOME" .ssh/authorized_keys \
  delorean-backup/package-inventory.txt delorean-backup/manual-packages.txt \
  | gpg --symmetric --cipher-algo AES256 --compress-algo none --output "$backup"
echo "${PIPESTATUS[@]}"
```

The initial archive used the same essential workflow but omitted SMART state (not installed yet) and used a different name. If either exit code is nonzero, stop, inspect the error and use a new destination for a retry. Never treat a partial encrypted file as a completed backup.

The archive is streamed directly into GPG, avoiding a separate plaintext tarball. The observed archive file mode was 600. Symmetric encryption protects confidentiality only as well as passphrase handling and the endpoints; it is not an access-control substitute.

## Linux integrity and decryption validation

```bash
sha256sum "$backup" > "$backup.sha256"
sha256sum -c "$backup.sha256"
gpg --no-symkey-cache --decrypt "$backup" | tar -tzf - > /dev/null
echo "${PIPESTATUS[@]}"
ls -lh "$backup"
```

Observed updated backup: OK, GPG reported AES256.CFB encrypted data, and both pipeline exit values were 0. Listing does not restore files or prove a system will boot; it establishes readability without writing extracted secrets to disk. Initial backup checksum was observed OK; separate initial archive readability output was not retained. The later updated archive provides direct evidence of this test.

## Windows CMD transfer and independent verification

Run in Windows CMD (not inside SSH and not PowerShell). Replace the placeholders with the trusted Ubuntu SSH account/address and actual archive filename. Confirm the destination directory exists first. If the SSH host key ever differs, verify it independently rather than blindly accepting a new key.

```cmd
mkdir "%USERPROFILE%\Delorean-Backups"
scp "<ADMIN>@<SERVER_IP>:~/delorean-backup/<ARCHIVE>.gpg" "%USERPROFILE%\Delorean-Backups"
scp "<ADMIN>@<SERVER_IP>:~/delorean-backup/<ARCHIVE>.gpg.sha256" "%USERPROFILE%\Delorean-Backups"
dir "%USERPROFILE%\Delorean-Backups"
certutil -hashfile "%USERPROFILE%\Delorean-Backups\<ARCHIVE>.gpg" SHA256
type "%USERPROFILE%\Delorean-Backups\<ARCHIVE>.gpg.sha256"
```

The actual transfer used a wildcard matching both the archive and digest. The individual commands above avoid unintentionally copying unrelated archives. Compare the 64-character hex digests without regard to case. The original checksum file contains an absolute Linux path; Windows verifies the bytes using the local path rather than running Linux's check command.

| Recovery point | Archive bytes, Windows directory | Linux SHA-256 | Windows digest comparison | Archive readability |
|---|---:|---|---|---|
| Initial | 139,749,737 | OK | Exact match observed | Not independently evidenced |
| Updated Phase 2 | 139,872,980 | OK | Exact match observed | GPG / tar both 0 |

Four files (two archives, two 138-byte checksum files) totaled 279,622,993 bytes in Windows. No recovery archive or hash value is distributed in this documentation.

## Security properties and limits

- Encryption: confidentiality against someone obtaining only the ciphertext and lacking the passphrase.
- SHA-256: independent detection of byte changes. An attacker who can replace both archive and digest can defeat an unauthenticated checksum comparison; preserve a trusted digest separately.
- SCP: encrypted transfer over the existing SSH authentication path.
- Off-host redundancy: mitigates isolated server disk loss; both machines are still at the same site and potentially online.
- Availability: full restoration remains untested; configuration backup alone cannot restore a complete OS.
- Passphrase: store separately in an appropriate secure recovery mechanism, not alongside archives in plaintext. Never upload either archive to GitHub.

Evidence: [P2-02–06 and P2-21–23](../../evidence/phase-02/README.md).
