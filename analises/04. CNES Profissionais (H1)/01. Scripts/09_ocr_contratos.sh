#!/bin/bash
# Etapa 3.1: OCR (tesseract, ingles) das 3 primeiras e 2 ultimas paginas dos contratos de entrada de cada troca.
# Uso: bash 09_ocr_contratos.sh ARQUIVO.pdf [...]   (arquivos de TCC/02. Documentos Claude/01. Contratos OS (PDFs))
P="$HOME/mnt/TCC/02. Documentos Claude/01. Contratos OS (PDFs)"
O="$HOME/mnt/TCC/03. Dados/04. CNES Profissionais (H1)/05. Trocas de gestor (Fase 3)/ocr_contratos"
T=$(mktemp -d)
for f in "$@"; do
  out="$O/${f%.pdf}.txt"; [ -s "$out" ] && { echo "ja existe $f"; continue; }
  n=$(pdfinfo "$P/$f" 2>/dev/null | awk '/^Pages/{print $2}'); [ -z "$n" ] && { echo "ERRO $f"; continue; }
  pags=$(printf "%s\n" 1 2 3 $((n-1)) $n | awk -v n=$n '$1>=1 && $1<=n' | sort -nu)
  : > "$out.part"
  for p in $pags; do
    pdftoppm -f $p -l $p -r 200 -gray -png "$P/$f" "$T/pg" >/dev/null 2>&1
    img=$(ls "$T"/pg*.png | head -1); echo "===== pagina $p de $n =====" >> "$out.part"
    tesseract "$img" - -l eng --psm 6 2>/dev/null >> "$out.part"; rm -f "$T"/pg*.png
  done
  mv "$out.part" "$out"; echo "ok $f ($n p.)"
done
rm -rf "$T"
