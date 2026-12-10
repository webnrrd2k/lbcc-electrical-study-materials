#!/usr/bin/env bash
# Build ELECT 212 worksheets.
#   ./build.sh            -> regenerate every worksheet (src/ws*.py) and build all PDFs
#   ./build.sh 06 07      -> only worksheets whose number starts with 06, 07
# Each src/wsNN_*.py computes its numbers, draws its figures, and writes NN_*.md.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONPATH="$PWD/lib"
pats=("$@"); [ ${#pats[@]} -eq 0 ] && pats=("")
for p in "${pats[@]}"; do
  for py in src/ws${p}*.py; do
    python3 "$py" >/dev/null
    n="$(basename "$py" .py)"; n="${n#ws}"
    md="$(ls ${n:0:2}_*.md)"
    html=".${md%.md}.build.html"
    pandoc "$md" -f markdown -t html5 -s --css worksheet.css -o "$html"
    weasyprint -q "$html" "${md%.md}.pdf"
    rm -f "$html"
    echo "built ${md%.md}.pdf ($(pdfinfo "${md%.md}.pdf" | awk '/Pages/{print $2}') pages)"
  done
done
