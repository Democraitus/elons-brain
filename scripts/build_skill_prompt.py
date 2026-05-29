#!/usr/bin/env python3
"""
Print ready-to-paste Claude subagent prompts for the next N pending skills.

Reads skills-manifest.json from the repo root. Each emitted prompt is the exact
text to drop into a Claude `Agent` tool call as the `prompt` argument. The
subagent reads elon/corpus/book-of-elon.txt at the specified line range, drafts
SKILL.md + evals/evals.json, self-grades, and returns content inline.

Usage:
    python3 scripts/build_skill_prompt.py                # list all pending
    python3 scripts/build_skill_prompt.py --next 15      # print prompts for next 15 pending
    python3 scripts/build_skill_prompt.py --version 2.1.0  # print all pending in this version bucket
    python3 scripts/build_skill_prompt.py --skill recruit-for-exceptional-ability  # one specific
"""
import argparse
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
MANIFEST = REPO_ROOT / "skills-manifest.json"

PROMPT_TEMPLATE = """Build one Claude Code skill grounded in "The Book of Elon" (Eric Jorgenson, 2026, Scribe Media).

**Skill name:** {name}
**What it captures:** {capture}
**Triggers when user is doing:** {triggers}

**Book source:**
- File: elon/corpus/book-of-elon.txt
- Primary lines: {line_start}-{line_end} (Chapter: "{chap}", in "{sect}")
- Read those lines first. Also read 30-50 lines before/after for context.

**Produce TWO artifacts inline** delimited with `===SKILL.MD===` and `===EVALS.JSON===` markers.

SKILL.md structure (follow exactly):
---
name: {name}
description: <120-180 words. PUSHY. List 5-8 concrete trigger phrases inline. End with: "Trigger eagerly even when the user does not name Musk or the framework.">
---

# {title}

> "<most powerful direct Musk quote from the chapter>"
> — Elon Musk, *The Book of Elon* (Chapter: {chap})

## What this skill captures
[1-2 paragraphs. Quote Musk naturally. End with the value the user gets.]

## When to use this skill
- [4-6 specific situations]

## The how-to
Numbered steps (4-7). EACH step:
1. Imperative instruction.
   > "<direct Musk quote from the chapter>"
   > — *The Book of Elon*
   [Optional 1-2 sentences on why this matters.]

## Common failure modes
[2-5 anti-patterns. Use Musk's explicit warnings where available.]

## When NOT to use this skill
[2-4 situations where this is the wrong tool.]

## Source
The Book of Elon by Eric Jorgenson (2026, Scribe Media). Chapter: "{chap}" (in "{sect}").

evals.json schema:
{{
  "skill_name": "{name}",
  "evals": [
    {{"id": 1, "name": "<short>", "prompt": "<realistic prompt>", "expected_output": "<brief>", "assertions": ["<objective>", ...]}},
    {{"id": 2, "name": "<short>", "prompt": "<another realistic prompt, ideally near-miss>", "expected_output": "<brief>", "assertions": [...]}}
  ]
}}

Each assertion must be objectively gradeable (substring presence, structure check, specific reference). 4-7 per eval. NO subjective quality assertions.

**Quality rubric** — self-check, regenerate if any fails (up to 3 attempts):
- Frontmatter present, description 120-180 words
- 5+ specific trigger phrases in description
- "Trigger eagerly..." line present
- All 6 body sections present
- Every how-to step has Musk quote + citation
- 2+ evals, 4+ objective assertions each

**Tone:** Direct, sharp, contrarian. Match Musk's voice. No corporate hedging.

**Important:** Do NOT attempt to write files (write permission denied for ~/.claude/skills/). Return both artifacts inline."""


def title_case(name: str) -> str:
    return " ".join(w.capitalize() for w in name.replace("-", " ").split())


def emit(skill: dict) -> str:
    return PROMPT_TEMPLATE.format(
        name=skill["n"],
        title=title_case(skill["n"]),
        capture=skill.get("capture", "<MISSING — fill from book>"),
        triggers=skill.get("triggers", "<MISSING — fill from book>"),
        line_start=skill["lines"][0],
        line_end=skill["lines"][1],
        chap=skill["chap"],
        sect=skill["sect"],
    )


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--next", type=int, default=0, help="Print prompts for next N pending skills")
    p.add_argument("--version", help="Print all pending skills in this planned_v bucket (e.g. 2.1.0)")
    p.add_argument("--skill", help="Print prompt for one specific skill by name")
    p.add_argument("--list", action="store_true", help="Just list all pending skill names + line ranges")
    args = p.parse_args()

    if not MANIFEST.exists():
        print(f"manifest not found at {MANIFEST}", file=sys.stderr)
        sys.exit(1)

    data = json.loads(MANIFEST.read_text())
    pending = [s for s in data["skills"] if s["s"] == "todo"]

    if args.list or (not args.next and not args.version and not args.skill):
        print(f"# {len(pending)} pending skills (of {data['total']} total)\n")
        by_v = {}
        for s in pending:
            by_v.setdefault(s.get("planned_v", "?"), []).append(s)
        for v in sorted(by_v):
            print(f"## v{v} ({len(by_v[v])} skills)")
            for s in by_v[v]:
                print(f"  - {s['n']:<45} [{s['t']}] lines {s['lines'][0]}-{s['lines'][1]}  ({s['chap']})")
            print()
        return

    if args.skill:
        match = [s for s in data["skills"] if s["n"] == args.skill]
        if not match:
            print(f"no such skill: {args.skill}", file=sys.stderr)
            sys.exit(1)
        print(emit(match[0]))
        return

    if args.version:
        bucket = [s for s in pending if s.get("planned_v") == args.version]
        for i, s in enumerate(bucket, 1):
            print(f"\n{'='*80}\n# Skill {i}/{len(bucket)}: {s['n']}\n{'='*80}\n")
            print(emit(s))
        return

    if args.next:
        for i, s in enumerate(pending[: args.next], 1):
            print(f"\n{'='*80}\n# Skill {i}/{args.next}: {s['n']}\n{'='*80}\n")
            print(emit(s))


if __name__ == "__main__":
    main()
