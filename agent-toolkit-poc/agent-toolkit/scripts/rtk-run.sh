#!/usr/bin/env bash
set -euo pipefail
[[ $# -gt 0 ]] || { echo 'Usage: rtk-run.sh COMMAND [ARG...]' >&2; exit 2; }
case "${TOOLKIT_RTK:-0}" in
  0) exec "$@" ;;
  1) command -v rtk >/dev/null || { echo 'RTK not installed' >&2; exit 127; }; exec rtk "$@" ;;
  *) echo 'TOOLKIT_RTK must be 0 or 1' >&2; exit 2 ;;
esac
