#!/usr/bin/env bash
set -euo pipefail

TARGET="${1:-$HOME/.codex/skills}"
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILLS_ROOT="$REPO_ROOT/skills"

if [ ! -d "$SKILLS_ROOT" ]; then
  echo "Cannot find skills directory: $SKILLS_ROOT" >&2
  exit 1
fi

mkdir -p "$TARGET"

for skill in "$SKILLS_ROOT"/*; do
  [ -d "$skill" ] || continue
  name="$(basename "$skill")"
  rm -rf "$TARGET/$name"
  cp -R "$skill" "$TARGET/$name"
  echo "Installed $name -> $TARGET/$name"
done

echo "SCI skills installed to $TARGET"
