#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -ne 1 ]; then
  echo "Usage: $0 <output-dir-or-report.tex>" >&2
  exit 1
fi

input_path=$1
if [ -d "$input_path" ]; then
  report_dir=$(cd "$input_path" && pwd)
  tex_file="$report_dir/report.tex"
else
  tex_file=$(cd "$(dirname "$input_path")" && pwd)/$(basename "$input_path")
  report_dir=$(dirname "$tex_file")
fi

if [ ! -f "$tex_file" ]; then
  echo "TeX file not found: $tex_file" >&2
  exit 1
fi

cd "$report_dir"

if command -v latexmk >/dev/null 2>&1; then
  latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error \
    "$(basename "$tex_file")"
elif command -v xelatex >/dev/null 2>&1; then
  xelatex -interaction=nonstopmode -halt-on-error -file-line-error \
    "$(basename "$tex_file")"
  xelatex -interaction=nonstopmode -halt-on-error -file-line-error \
    "$(basename "$tex_file")"
else
  echo "Neither latexmk nor xelatex was found in PATH." >&2
  exit 1
fi

pdf_file="${tex_file%.tex}.pdf"
if [ ! -f "$pdf_file" ]; then
  echo "PDF was not produced: $pdf_file" >&2
  exit 1
fi

echo "report_dir=$report_dir"
echo "tex_file=$tex_file"
echo "pdf_file=$pdf_file"
