# Windows 2814 Professional (ピンク)

Unofficial fan-made Debian 13 + XFCE live system. Not a Microsoft product; no Microsoft files are used.
In-universe: released September 21, 1999; support ended April 20, 2009. "Built on NT Technology" is flavour text (the kernel is Linux).

## Build
On Debian 13 amd64 (real machine or VM, about 20 GB free, internet):

    sudo ./BUILD.sh

With Docker on Linux:

    docker run --rm --privileged -v "$PWD:/src" -w /src debian:trixie ./BUILD.sh

No Linux: put this folder in a GitHub repository (include the hidden `.github` folder), open Actions, run "Build ISO", download the artifact.

`Windows_2814_Professional.iso` is created only if QEMU reaches the desktop in both BIOS and UEFI modes. Otherwise you get `unverified.iso` or nothing; check `build.log` and `qemu-*.log`.

## Layout
- `BUILD.sh`: build and test
- `tools/`: artwork generator, boot test
- `art/`: GRUB theme and preview artwork
- `config/`: packages, hooks, Plymouth splash, desktop theme, panel, dialogs

The test proves the desktop starts, not that it looks right. Check the splash, menus and installer by eye.
