#!/bin/zsh
# Converts the licensed PDFs (TOGAF Standard + Udemy course) to searchable text.
# Output goes to a text/ folder INSIDE each git-ignored source folder, so it is never committed.
# Re-run after adding new PDFs.
set -e
cd "$(dirname "$0")/.."
for dir in togaf-standard-10th*/ udemy-course-materials/; do
  [[ -d "$dir" ]] || continue
  mkdir -p "$dir/text"
  for pdf in "$dir"/*.pdf(N); do
    out="$dir/text/$(basename "${pdf%.pdf}").txt"
    echo "Extracting $pdf -> $out"
    swift tools/extract-pdf-text.swift "$pdf" > "$out"
  done
done
