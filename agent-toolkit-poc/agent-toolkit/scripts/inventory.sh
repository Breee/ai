#!/usr/bin/env bash
set -u
for cmd in agentsync uniget opencode gcx glab gh kubectl helm argocd go gopls uv ruff rtk; do
  if command -v "$cmd" >/dev/null; then
    printf '\n--- %s ---\n' "$cmd"
    case "$cmd" in go|gcx|helm|argocd|gh|glab) "$cmd" version 2>&1 | head -n 8;; kubectl) kubectl version --client 2>&1 | head -n 8;; *) "$cmd" --version 2>&1 | head -n 8;; esac
  fi
done
