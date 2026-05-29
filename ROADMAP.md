# Roadmap

The library is complete (72 mental models distilled from *The Book of Elon*). v3.0.0 added the `/elon` conversational meta-skill; v4.0.0 restructured the repo so the brain (book + skills + recipes) is the primary product.

## Version history

| Version | Date | Theme | Skills |
|---|---|---|---|
| v1.0.0 | 2026-05-26 | Initial: `the-algorithm` (originally `musk-5-step`) | 1 |
| v2.0.0 | 2026-05-26 | Foundational thinking + cost/design + execution/urgency + factory + org-comms | 16 |
| v2.1.0 | 2026-05-26 | People & hiring + crisis leadership + risk/iteration + sequenced strategy | 27 |
| v2.2.0 | 2026-05-26 | Engineering depth + urgency tail + org-comms | 37 |
| v2.3.0 | 2026-05-26 | Strategy & positioning (Tesla/SpaceX/SolarCity narratives) | 46 |
| v2.4.0 | 2026-05-26 | Sub-patterns & long tail; library complete | 72 |
| v3.0.0 | 2026-05-27 | `/elon` conversational meta-skill added | 73 |
| v4.0.0 | 2026-05-27 | Self-contained brain restructure (book + skills + recipes bundled); pack as derived `.zip` | 73 |

## What's not yet here

- **First real-conversation eval** against the new brain structure — install locally, ask a real question, verify the brain `Read`s the right `MODEL.md` files and `Grep`s the book corpus correctly
- **More recipes** under `elon/recipes/` beyond `founder-go-nogo` — natural candidates: `design-review`, `hiring-decision`, `schedule-attack`, `incident-postmortem`
- **Anti-trigger fixes** for the 6 skills flagged by the negative-prompt eval as over-eager: `recruit-for-exceptional-ability`, `best-part-is-no-part`, `failure-is-irrelevant-unless-catastrophic`, `you-have-to-blow-things-up`, `find-design-necessity`, `going-all-in-again`, `word-of-mouth-over-marketing`

## Skill anatomy

Each mental model is a directory under `elon/skills/<name>/`:

- **`MODEL.md`** — YAML frontmatter (`name`, `description`, `stacks_with`) + body (opening book quote, what it captures, when to use, how-to with cited steps, common failure modes, when NOT to use, source)
- **`evals/evals.json`** — 2–3 trigger-test prompts with objective assertions

When the pack is built via `scripts/build-pack.sh`, `MODEL.md` is renamed `SKILL.md` so each subdirectory is a valid standalone Claude Code skill in the distributed `elons-brain-pack.zip`.

## Cluster taxonomy

Each skill is tagged with one of: `thinking`, `engineering`, `execution`, `manufacturing`, `org-comms`, `people-hiring`, `leadership-crisis`, `capital-founder`, `risk-iteration`, `strategy-positioning`, `product-quality`.

Full per-skill metadata (cluster, chapter, line range in the bundled book text) lives in [`skills-manifest.json`](skills-manifest.json).
