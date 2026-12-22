# Roadmap

Where the skill has been and where it's going.

## Current — v1.12.3 (v1.11 + answer books in collapsible boxes, full questions and figures shown)

Nine modes, fully implemented:

- **GENERATE** — lecture material → structured Obsidian note (self-test answers hidden in collapsed `[!check]-` callouts, v1.8; older notes get theirs via "补 self-test 答案"; full working for calculations, v1.10), with opt-in atomic concept extraction + opt-in MOC auto-update (diff-preview before write) at the end.
- **LINT** — 16 health checks across YAML / wikilinks / MOC / diagrams / prev-next / naming / formula layout / self-test answers / calculation working (v1.10), with interactive auto-fix flow.
- **CANVAS** — one subject Mind Map (v1.4): text cards with short descriptions, tree edges only, revision drag-zones. Replaced the laggy Knowledge Map / Exam Map / per-lecture canvases.
- **REVISION** — multi-lecture exam revision pack: TLDR roll-up, high-frequency concepts, how the concepts connect (v1.5), merged cheat sheet, exam-likely list, formulas, combined self-test with its hidden answers, study path from the concepts the user says they are unsure of (v1.5.1).
- **DRILL** (v1.9) — exam drill pack from question files (past-year papers, quizzes, tutorials, labs, in-class slide questions) plus optional lecturer tips: tips map, question-type frequency, drill order, a method card of ~3 SOPs linked to atomic notes, worked solutions in collapsed `[!check]-` callouts walking the SOP step codes (each sourced: `note §…` / `official answer` / `AI-derived (checked in …)`; full working for calculations, v1.10), code-to-recognise table, coverage table, sourced pitfalls only. `--variants` adds labelled AI-made variations.
- **ANSWER** (v1.11, layout v1.12) — exam-writing answer books (`Revision/{SUBJECT} - Answer Book (Concepts / Calculation, {scope}).md`) rewritten from an existing Drill Pack. Every `###` question has one collapsed `[!example]- Answer` box with nested success / warning / tip boxes. Concepts: tables for one-line points, bold heading + bullets otherwise, verdict in a success box. The full question (text, data, options, figures) sits under each heading (v1.12.2–v1.12.3). Calculation: Given → one short math block per step (one equation per line, no step-label column) → Answer box; verbatim pack numbers, links back to Drill Pack Level headings for long term-by-term sums; no new content; Common mistake boxes only from sourced pitfalls / tips / `[!warning]`.
- **TRACKER** — Obsidian Bases (`.base`) database view of all lectures in a subject. Five views: All / Exam Priority / To Revise / Done / Cards.
- **EXTRACT-ATOMIC** — backfill atomic concept notes from previously generated lecture notes. No PDF re-processing. Atomic notes carry intro + diagram + key points + **worked example** (block 6) for cross-lecture standalone use.
- **STATUS** (v1.6) — read-only report of where a subject's notes stand (lecture gaps, atomic coverage, MOC, source coverage, Mind Map, revision packs, tracker) and up to 3 next steps, each as the phrase to say. "help" prints the mode table.

Plus:

- Universal MOC + Tracker templates (subject-substitutable).
- CSS snippet for `#level/1` / `#level/2` / `#level/3` concept tag pills — fully Style-Settings-driven (colors, radius, padding, font size/weight, letter spacing, border, drop shadow, uppercase toggle).
- Content-type conventions covering formulas / algorithms / code / taxonomies / timelines / schools-of-thought / case studies / people contributions / cause-and-effect / definitions / processes / UML.

## Shipped in v1.3 (closing the feature-complete checklist)

- ✅ **MOC auto-update in GENERATE** — locates `{SUBJECT} - MOC.md`, plans an insertion in lecture-number order matching existing formatting, shows a unified-diff preview, writes only after explicit confirmation. Skips MOCs with complex layouts (Dataview blocks, mixed lists) to avoid stomping user-curated sections.
- ✅ **Atomic-note quality boost** — atomic notes now include block 6 (worked example) in addition to intro + diagram + key points. Applies in both GENERATE's opt-in extraction and EXTRACT-ATOMIC backfill.
- ✅ **Style Settings expansion** — text color, vertical padding, font size, font weight, letter spacing, border (width/style/color), drop shadow, uppercase toggle — all exposed in the Style Settings UI.
- 🔧 **Additional content-type rules** — added on demand as users hit new subjects; treated as patches, not roadmap items.

## Beyond v1.3 — maintenance mode

The skill is intentionally **not** trying to grow into an unbounded tool. Features that are explicitly out of scope:

- ❌ **Live writing assistance** (compose new content from scratch) — there are general-purpose Claude prompts for that; lecture-notes is a transformer of given material.
- ❌ **Query mode / Ask-my-notes** — natural-language Q&A across the vault. Different skill (also: Obsidian search + Claude works for this without a custom skill).
- ❌ **AI-inferred pitfalls** — extracting "common mistakes" beyond the `> [!warning]` callouts already in source lectures. AI inference here is unreliable; better to let users mark warnings explicitly.
- ❌ **Auto-extraction of every concept on every lecture** — would pollute the vault. Opt-in extraction is the conscious choice.
- ❌ **Mathematical proofs / derivations** — out of scope; we extract and format what's in the source material.

If your needs hit an "out of scope" item, fork or write a sibling skill — the router + modes pattern is easy to extend independently.

## Versioning

Semantic-ish:

- **Major** (v1 → v2): if the SKILL.md description or any mode's I/O contract changes in a way that breaks existing scripted usage.
- **Minor** (v1.2 → v1.3): adding a new mode, expanding content-type rules, adding new template.
- **Patch** (v1.2 → v1.2.1): bug fixes, syntax corrections, new CSS, doc updates.
