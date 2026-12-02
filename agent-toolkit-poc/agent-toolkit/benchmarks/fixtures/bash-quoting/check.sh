#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
d=$(mktemp -d); trap 'rm -rf "$d"' EXIT
mkdir "$d/with space"; touch "$d/with space/a b" "$d/with space/c"
diff -u <(printf 'a b\nc\n') <(bash list.sh "$d/with space" | LC_ALL=C sort)
