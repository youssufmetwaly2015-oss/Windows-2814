# Running and installing

## "No bootable medium found"
This means the VM has no bootable disc attached.
- VirtualBox: Settings > Storage > click the empty optical drive > choose `Windows_2814_Professional.iso`. Type: Debian (64-bit), 4 GB RAM.
- VMware: CD/DVD > Use ISO image file > tick "Connect at power on".
- USB stick: write it with balenaEtcher or Rufus (DD mode). Don't just copy the file.
- The PC or VM must be 64-bit Intel/AMD.
- Secure Boot is not tested; turn it off if the disc is refused.

## QEMU

    qemu-system-x86_64 -enable-kvm -m 4096 -cdrom Windows_2814_Professional.iso -boot d

## Install
1. Boot the live desktop (logs in automatically).
2. Open "Install Windows 2814" (the Calamares installer; some screens still say Debian).
3. Back up first: "Erase disk" deletes everything on the chosen disk.
4. Finish, remove the ISO, reboot.
