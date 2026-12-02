#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
while IFS=$'\t' read -r profile package binary status; do
  [[ "$profile" == profile ]] && continue
  if command -v "$binary" >/dev/null; then printf '%s\tavailable\n' "$binary"; else printf '%s\tmissing (%s)\n' "$binary" "$status"; fi
done < tools/catalog.tsv
if command -v agentsync >/dev/null; then agentsync doctor; fi
