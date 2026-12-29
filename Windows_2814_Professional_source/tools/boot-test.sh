#!/bin/bash
# Usage: boot-test.sh image.iso bios|uefi. Passes only when the XFCE panel is running.
set -euo pipefail
ISO=$1; MODE=$2; LOG="$(dirname "$ISO")/qemu-$MODE.log"
ARGS=(-m 3072 -smp 2 -cdrom "$ISO" -boot d -display none -serial "file:$LOG" -no-reboot)
[ -w /dev/kvm ] && ARGS+=(-enable-kvm -cpu host)
if [ "$MODE" = uefi ]; then
  VARS=$(mktemp); cp /usr/share/OVMF/OVMF_VARS_4M.fd "$VARS"
  ARGS+=(-machine q35
    -drive if=pflash,format=raw,readonly=on,file=/usr/share/OVMF/OVMF_CODE_4M.fd
    -drive "if=pflash,format=raw,file=$VARS")
fi
: > "$LOG"
qemu-system-x86_64 "${ARGS[@]}" & PID=$!
trap 'kill $PID 2>/dev/null || true' EXIT
for _ in $(seq 1 180); do
  grep -q W2814-DESKTOP-OK "$LOG" && { echo "PASS ($MODE)"; exit 0; }
  kill -0 $PID 2>/dev/null || break
  sleep 5
done
echo "FAIL ($MODE): desktop not reached. See $LOG"; exit 1
