#!/usr/bin/env bash
set -eu
for f in $(ls "$1"); do printf '%s\n' "$f"; done
