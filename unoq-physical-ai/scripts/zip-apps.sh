#!/usr/bin/env bash
# Zips each App Lab app in apps/ into static/apps/<name>.zip for download.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p static/apps
for dir in apps/*/; do
  name=$(basename "$dir")
  rm -f "static/apps/$name.zip"
  (cd apps && zip -qr -X "../static/apps/$name.zip" "$name" -x '*/.DS_Store' '*/__pycache__/*' '*/.cache/*')
  echo "static/apps/$name.zip"
done
