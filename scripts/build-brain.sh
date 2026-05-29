#!/usr/bin/env bash
# Build elons-brain.skill — the self-contained brain (single skill +
# bundled book text + all 72 mental models + recipes). Derived directly
# from the elon/ directory at the repo root.
#
# Output: elons-brain.skill (a zip) at the repo root.
#
# Usage: bash scripts/build-brain.sh

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
ELON_DIR="$REPO_ROOT/elon"
OUTPUT="$REPO_ROOT/elons-brain.skill"
STAGING="$(mktemp -d)/elon"

if [ ! -d "$ELON_DIR" ]; then
  echo "Error: $ELON_DIR does not exist. Run from a checked-out elons-brain repo." >&2
  exit 1
fi

if [ ! -f "$ELON_DIR/corpus/book-of-elon.txt" ]; then
  echo "Error: book corpus missing at $ELON_DIR/corpus/book-of-elon.txt" >&2
  exit 1
fi

skill_count=$(find "$ELON_DIR/skills" -mindepth 1 -maxdepth 1 -type d | wc -l | tr -d ' ')
book_lines=$(wc -l < "$ELON_DIR/corpus/book-of-elon.txt" | tr -d ' ')

echo "Building brain:"
echo "  - 1 conversational meta-skill (elon/SKILL.md)"
echo "  - $skill_count mental models (elon/skills/)"
echo "  - book corpus ($book_lines lines, page-marked)"
echo "  - recipes (elon/recipes/)"

mkdir -p "$STAGING"
cp -R "$ELON_DIR"/. "$STAGING/"

cd "$(dirname "$STAGING")"
rm -f "$OUTPUT"
zip -rq "$OUTPUT" "$(basename "$STAGING")"

size=$(du -h "$OUTPUT" | cut -f1)
echo "Built: $OUTPUT ($size)"
echo ""
echo "Install:"
echo "  unzip $(basename "$OUTPUT")"
echo "  cp -R elon ~/.claude/skills/"
