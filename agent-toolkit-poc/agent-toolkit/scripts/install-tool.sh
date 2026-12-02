#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
[[ $# == 1 ]] || { echo 'Usage: install-tool.sh PACKAGE (review uniget catalog first)' >&2; exit 2; }
awk -F '\t' -v p="$1" 'NR>1 && $2==p {found=1} END {exit !found}' tools/catalog.tsv || { echo 'Unknown candidate' >&2; exit 2; }
command -v uniget >/dev/null
uniget install "$1"
