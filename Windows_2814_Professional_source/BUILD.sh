#!/bin/bash
# Build and boot-test Windows 2814 Professional on Debian 13 (trixie), as root.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
[ "$(id -u)" = 0 ] || { echo "Run with: sudo ./BUILD.sh"; exit 1; }
. /etc/os-release
[ "${VERSION_CODENAME:-}" = trixie ] || { echo "Debian 13 (trixie) is required."; exit 1; }

apt-get update
apt-get install -y live-build python3-pil fonts-noto-cjk fonts-dejavu-core qemu-system-x86 ovmf

# Linux filesystem needed (not a Windows or shared folder)
WORK="${WORK:-/var/tmp/w2814-build}"
[ -d "$WORK" ] && (cd "$WORK" && lb clean --purge) || true
rm -rf "$WORK"; mkdir -p "$WORK"; cd "$WORK"

lb config \
  --distribution trixie --architectures amd64 \
  --binary-images iso-hybrid \
  --bootloaders "grub-pc grub-efi" \
  --debian-installer none \
  --archive-areas "main contrib non-free-firmware" \
  --iso-volume WIN2814PRO \
  --iso-application "Windows 2814 Professional (unofficial fan project)" \
  --bootappend-live "boot=live components quiet splash username=user hostname=windows2814 console=ttyS0,115200 console=tty0 plymouth.ignore-serial-consoles"

cp -a "$ROOT/config/." config/
python3 "$ROOT/tools/make_art.py" "$WORK/config/includes.chroot"

# GRUB: start from live-build's templates, then apply our theme
mkdir -p config/bootloaders
cp -aL /usr/share/live/build/bootloaders/grub-pc config/bootloaders/
G=config/bootloaders/grub-pc
rm -f $G/splash.svg* $G/splash.png
cp config/includes.chroot/usr/share/backgrounds/w2814/grub.png $G/splash.png
mkdir -p $G/live-theme
cp "$ROOT/art/grub-theme.txt" $G/live-theme/theme.txt
printf '\nset default=0\nset timeout=5\n' >> $G/config.cfg

lb build 2>&1 | tee "$ROOT/build.log"
ISO=$(ls "$WORK"/*.iso | head -1)
cp "$ISO" "$ROOT/unverified.iso"

"$ROOT/tools/boot-test.sh" "$ROOT/unverified.iso" bios
"$ROOT/tools/boot-test.sh" "$ROOT/unverified.iso" uefi
mv "$ROOT/unverified.iso" "$ROOT/Windows_2814_Professional.iso"
(cd "$ROOT" && sha256sum Windows_2814_Professional.iso > Windows_2814_Professional.iso.sha256)
echo "SUCCESS: Windows_2814_Professional.iso passed BIOS and UEFI boot tests."
