# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

# Maintainer context for Claude Code

Read this if you're working **on the skill itself** (editing `modes/`, adjusting the router, updating templates). For "how to use the skill," see `docs/workflow.md`. For an example of a *vault-side* `CLAUDE.md` (what users put in their Obsidian vault), see `examples/vault-CLAUDE.md`.

## What this repo is

A **Claude Code skill** in folder format. Nine modes (`generate` / `lint` / `canvas` / `revision` / `drill` / `answer` / `tracker` / `extract-atomic` / `status`) dispatched by a thin router (`SKILL.md`). Plus templates, CSS, and docs.

Production install path: `~/.claude/skills/lecture-notes/` (or a symlink to this clone).

## Architecture in 30 seconds

```
SKILL.md (router)
    │  detect mode from user input
    ▼
modes/{generate,lint,canvas,revision,drill,answer,tracker,extract-atomic,status}.md
    │  each is a self-contained instruction set
    ▼
output to user's vault (lecture .md / atomic .md / .canvas / .base)
```

The router's only job is dispatch. **Rules live in the mode files.** Adding a mode = create a new `modes/{name}.md` + add a routing row to `SKILL.md`. See `docs/design-rationale.md` § "Why router + modes?" for the reasoning.

> ⚠️ **GENERATE sits upstream of every other mode.** A bug there propagates silently to atomic notes, canvas, MOC, revision pack, and tracker. Treat GENERATE changes with more caution than any other mode — silent data loss in GENERATE is the most expensive failure mode this skill has.

## Known open bugs

Bug reports live in the user's Obsidian vault under `Claude Code/lecture-notes/问题追踪/` (not in this repo; was `Knowledge/Skills Problem/` until 2026-10-22). When picking up maintenance work, check there first.

- **Open:** GENERATE has no rule that every formula in the slides must appear in the note; worked examples have no rule against mixed-in explanations or raw `{}` set literals (layout half fixed in v1.6.2 / v1.10); no mode can redo one section from the PDF.
- **P0 — GENERATE outline-vs-body reconciliation** *(resolved: fix landed v1.3.0, 23 later lecture notes carry the record; the original fixture was not re-run)*. PDFs whose OUTLINE slide doesn't list every body section used to cause GENERATE to drop the unlisted sections without warning. Repro: `Lec05 Data Mining.pdf` — outline listed 5 sections but body had 7; `GROUPING` was silently dropped. Fix lives in `modes/generate.md` ("Source coverage reconciliation" section) and `modes/lint.md` (check **C5 — body-coverage audit**). Any GENERATE change must keep both intact.
- **P1 — CANVAS exam-map lag + per-chapter redundancy** *(fixed v1.4, 2026-10-14)*. Root cause was `file` nodes: each card rendered the whole note, Mermaid included (ALGO Exam Map: 88 embeds, ~9,600 lines, 168 diagrams, 478 edges). Node count was not the problem. Fix: one subject Mind Map per subject, text cards only, tree edges only, built by `scripts/mindmap_canvas.py` (ALGO: 104 cards / 100 edges, smooth). Per-lecture canvases and the Knowledge/Exam Map variants are retired. Don't reintroduce `file` nodes or cross-reference edges in `modes/canvas.md`.

### Regression fixture (informal)

`Lec05 Data Mining.pdf` (DSF / CDS6214) is the de-facto regression case for the outline-vs-body bug. A correct GENERATE pass must produce a note with **all 7 body sections including `GROUPING`** (the 5 outline sections + `GROUPING` + `SIMILARITY MEASURES`). Re-run this fixture after any GENERATE change.

## When editing

### Editing a mode file
- Each mode file should be **self-contained** — don't reference rules in other modes. If two modes need the same rule, duplicate it (it's instructions, not code; DRY-violation cost is low).
- Keep the **Boundaries** section at the bottom of each mode honest. Add to it as you discover edge cases.
- Mode files are user-facing prompts, not internal code. Write them in **plain language**, with concrete examples.

### Editing the router (`SKILL.md`)
- The `description:` field is **load-bearing** — it's what tells Claude when to route to this skill in the first place. Be specific. Long descriptions are OK; they only cost tokens once per session.
- Trigger lists in the mode-detection table can include **Chinese phrases** — the user works bilingually.
- Don't add complex routing logic. Keep it to "match phrase → read mode file."

### Editing templates
- `templates/subject-MOC-template.md` and `templates/subject-tracker-template.base` are filled in per subject. The tracker uses `{{SUBJECT}}` (TRACKER substitutes it); the MOC uses `SUBJECT_CODE` / `[SUBJECT-CODE]`, which the user replaces by hand.
- **Bases syntax** (`.base` files): YAML frontmatter properties are referenced **without** the `file.` prefix (e.g. `subject == "DSF"`, not `file.subject == "DSF"`). The `file.*` prefix is reserved for built-in File properties (`file.name`, `file.path`, `file.mtime`).

### Editing the CSS snippet
- Variables exposed via `@settings` block must be referenced as `var(--variable-name)` in CSS rules.
- Pill styling targets `a.tag[href="#level/N"]` selectors. Avoid changes that affect non-skill tags.

## Version conventions

- **Major** (v1 → v2): SKILL.md description changes or a mode's I/O contract breaks scripted usage.
- **Minor** (v1.2 → v1.3): new mode, expanded content-type rules, new template.
- **Patch** (v1.2 → v1.2.1): bug fixes, syntax corrections, CSS, docs.

After every release, update both `CHANGELOG.md` and `docs/roadmap.md` (move shipped items out of "next" into "current").

## Out-of-scope (don't add)

These were explicitly considered and rejected. Re-opening them needs strong evidence the original decision was wrong.

- ❌ Live writing assistance (compose new content from scratch — different use case). DRILL's worked solutions don't count: they derive answers to existing questions, like GENERATE's worked examples; only `--variants` composes new questions, and they are labelled AI-made.
- ❌ Query mode / ask-my-notes (separate skill territory).
- ❌ AI-inferred pitfalls (unreliable; user marks `> [!warning]` explicitly). DRILL therefore has no "check before you hand in" list: its pitfalls come only from a marking scheme, the lecturer's tips or `> [!warning]` callouts.
- ❌ Auto-extract every concept on every lecture (vault pollution; opt-in is intentional).
- ❌ Mathematical proofs / derivations (out of scope).

See `docs/roadmap.md` § "Beyond v1.3" for full reasoning.

## Testing the skill

There's no automated test suite. Validation is end-to-end:

1. Drop a PDF (or pasted text) into Claude Code with a clone of this repo symlinked at `~/.claude/skills/lecture-notes/`.
2. Verify GENERATE produces a `.md` matching `examples/sample-lecture-note.md`'s shape.
3. Try edge cases: lecture without course code, lecture with non-CS content (humanities, medicine), lecture with no clear concepts (review session).
4. After 3+ lectures exist, run LINT → EXTRACT-ATOMIC → CANVAS → REVISION → DRILL → ANSWER → TRACKER → STATUS in sequence; each should reach a usable output without errors.

When changing mode rules, **re-run the affected mode** on a representative input before committing. Mode rules are instructions to Claude, not code — bugs surface only at runtime.

## Commit conventions

- Co-authored commits: include a `Co-Authored-By: Claude {model} <noreply@anthropic.com>` line naming the model that did the work at the end of the commit message (when Claude generated the change).
- Group related changes per commit. v1.2 was one big commit because the modes are interdependent; v1.2.1 split out a fix because it was independent.
- Don't push to `main` unless changes pass an end-to-end sanity check.

## Don't do these

- ❌ Don't add hidden state to modes (no "remember between invocations" — each invocation is fresh).
- ❌ Don't reference user-specific paths or subjects in mode files. The skill is subject-agnostic.
- ❌ Don't introduce dependencies on specific Obsidian plugins for **core** functionality. Advanced Canvas's dotted line is a *graceful enhancement* (degrades to plain cyan without it). Style Settings is *optional UI sugar*. Bases is **required only for the TRACKER mode**, which is documented.
- ❌ Don't add bash scripts or executable code to the skill folder. Skills are Markdown instructions to Claude, not programs. **One exception:** `scripts/mindmap_canvas.py` (CANVAS mode) — laying out and checking 100+ canvas cards by hand was unreliable, so geometry and the overlap / broken-link / missing-description checks live in code. Judgement work (topic grouping, card descriptions) stays in `modes/canvas.md`. Keep it to that: don't add scripts for anything Claude can do reliably from instructions.
