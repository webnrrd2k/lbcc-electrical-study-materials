#!/usr/bin/env bash
# Build PDFs from the worksheet / test-review markdown files.
# Usage: ./build.sh file1.md [file2.md ...]   (PDF is written next to each .md)
set -euo pipefail
CSS="$(cd "$(dirname "$0")" && pwd)/worksheet.css"
for md in "$@"; do
  dir="$(cd "$(dirname "$md")" && pwd)"; base="$(basename "${md%.md}")"
  html="$dir/.${base}.build.html"
  pandoc "$md" -f markdown+hard_line_breaks -t html5 -s --css "$CSS" -o "$html"
  weasyprint -q "$html" "$dir/$base.pdf"
  rm -f "$html"
  echo "built $dir/$base.pdf"
done
