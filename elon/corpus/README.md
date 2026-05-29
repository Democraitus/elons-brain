# Corpus

The primary source material the `elon` brain reads from.

## `book-of-elon.txt`

Full plaintext of ***The Book of Elon*** by Eric Jorgenson (Scribe Media, 2026), freely distributed by the author. 401 pages, ~8K lines.

Page boundaries are preserved as `=== PAGE N ===` markers, so the brain can cite specific pages when quoting.

## How the brain uses this

The `elon` skill's procedure (in the parent `SKILL.md`) tells Claude to:

1. `Grep` this file for topic terms when a relevant chapter is identified
2. `Read` ±20 lines around hits to get full context
3. Quote the actual passage in the cited answer, noting the page number

This is the ground-truth corpus. The 72 mental-model SKILL.md files in `../skills/` carry distilled how-to steps with ~380 verified citations into this same text — they're the digested form, this is the raw form.

## Why this file is in the repo

Jorgenson released the book under terms that allow free distribution. The repo includes it so the brain works out of the box on any machine — no extraction step, no manual setup. Buying the physical or ebook copy is still encouraged; this text is for the AI to read, not a replacement for human reading.
