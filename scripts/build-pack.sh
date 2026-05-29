#!/usr/bin/env bash
# Build elons-brain-pack.zip — the 72 mental models as a flat distribution
# of individual Claude Code skills, with each skill directory at the root
# of the zip. Derived from elon/skills/ (single source of truth).
#
# Output: elons-brain-pack.zip at the repo root.
#
# Install by the consumer:
#   unzip elons-brain-pack.zip -d ~/.claude/skills/
#
# Usage: bash scripts/build-pack.sh

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
ELON_SKILLS="$REPO_ROOT/elon/skills"
OUTPUT="$REPO_ROOT/elons-brain-pack.zip"
STAGING="$(mktemp -d)/staging"

if [ ! -d "$ELON_SKILLS" ]; then
  echo "Error: $ELON_SKILLS does not exist. Run from a checked-out elons-brain repo." >&2
  exit 1
fi

skill_count=$(find "$ELON_SKILLS" -mindepth 1 -maxdepth 1 -type d | wc -l | tr -d ' ')
echo "Building pack from $skill_count skills under $ELON_SKILLS"

mkdir -p "$STAGING"
cp -R "$ELON_SKILLS"/* "$STAGING/"

# Rename MODEL.md → SKILL.md in each skill dir. The source uses MODEL.md so
# the brain zip (elons-brain.skill) contains exactly one SKILL.md — the
# brain's installer requires that. The pack distributes each subdir as a
# standalone Claude Code skill, so each needs its own SKILL.md.
for d in "$STAGING"/*/; do
  if [ -f "$d/MODEL.md" ]; then
    mv "$d/MODEL.md" "$d/SKILL.md"
  fi
done

# Zip with the 72 skill dirs at the archive root (no wrapper directory).
# Install with: unzip elons-brain-pack.zip -d ~/.claude/skills/
cd "$STAGING"
rm -f "$OUTPUT"
zip -rq "$OUTPUT" .

size=$(du -h "$OUTPUT" | cut -f1)
echo "Built: $OUTPUT ($size, $skill_count skills at archive root)"
echo ""
echo "Install:"
echo "  unzip $(basename "$OUTPUT") -d ~/.claude/skills/"
