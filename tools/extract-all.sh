#!/usr/bin/env bash
# Converts the licensed PDFs (TOGAF Standard + Udemy course) to searchable text.
# Output goes to a text/ folder INSIDE each git-ignored source folder, so it is never committed.
# Re-run after adding new PDFs.
#
# Works on macOS and Windows (Git Bash):
#   - uses pdftotext if installed (Windows Git Bash has it; on macOS: brew install poppler)
#   - otherwise uses Swift + PDFKit (built into macOS with the Xcode command line tools)
set -e
cd "$(dirname "$0")/.."
shopt -s nullglob

if command -v pdftotext >/dev/null 2>&1; then
  extract() { pdftotext -enc UTF-8 "$1" "$2"; }
elif command -v swift >/dev/null 2>&1; then
  extract() { swift tools/extract-pdf-text.swift "$1" > "$2"; }
else
  echo "Error: need pdftotext or swift to extract PDF text." >&2
  exit 1
fi

for dir in togaf-standard-10th*/ udemy-course-materials/; do
  [ -d "$dir" ] || continue
  mkdir -p "$dir/text"
  for pdf in "$dir"*.pdf; do
    out="$dir/text/$(basename "${pdf%.pdf}").txt"
    echo "Extracting $pdf -> $out"
    extract "$pdf" "$out"
  done
done
