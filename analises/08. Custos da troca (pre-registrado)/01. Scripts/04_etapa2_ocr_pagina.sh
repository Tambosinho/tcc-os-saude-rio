#!/bin/bash
# args: pdf page outdir
pdf="$1"; p="$2"; out="$3"; b=$(basename "$pdf" .pdf)
o="$out/${b}__p$(printf %03d $p)"
[ -s "$o.txt" ] && exit 0
pdftoppm -f $p -l $p -r 200 -gray -png "$pdf" "/tmp/ocr_${b}_$p" && img=$(ls /tmp/ocr_${b}_$p*.png | head -1) && \
OMP_THREAD_LIMIT=1 tesseract "$img" "$o" -l por --psm 3 >/dev/null 2>&1; rm -f /tmp/ocr_${b}_$p*.png
