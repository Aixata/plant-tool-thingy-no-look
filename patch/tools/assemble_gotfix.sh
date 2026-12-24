#!/bin/bash
set -euo pipefail
if [ "$#" -gt 0 ]; then out=$(realpath -m "$1"); fi
cd "$(dirname "$0")"
out=${out:-gotfix.bin}
mkdir -p "$(dirname "$out")"
aarch64-linux-gnu-as gotfix.s -o gotfix.o
aarch64-linux-gnu-ld -Ttext=0 gotfix.o -o gotfix.elf
aarch64-linux-gnu-objcopy -O binary -j .text gotfix.elf "$out"
ls -l "$out"
