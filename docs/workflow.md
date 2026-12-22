# Workflow

How the lecture-notes skill fits into a study cycle, from first PDF to night-before-exam revision.

## The 5-stage study cycle

```
┌─────────────┐    ┌──────────┐    ┌────────────┐    ┌─────────────┐    ┌───────────────┐
│ Get lecture │ →  │ GENERATE │ →  │ Review +   │ →  │ Build out   │ →  │ Revision      │
│ material    │    │ note     │    │ atomic     │    │ Canvas +    │    │ pack +        │
│ (PDF/PPT)   │    │ + lint   │    │ extraction │    │ Tracker     │    │ self-test     │
└─────────────┘    └──────────┘    └────────────┘    └─────────────┘    └───────────────┘
```

### Stage 1 — Get lecture material

Drop the PDF / PPT / slide deck / screenshot into Claude Code chat. The skill auto-triggers on file upload. If it doesn't, type *"use the lecture-notes skill on this lecture."*

### Stage 2 — Generate the lecture note

The **GENERATE** mode produces a single `.md` file with:

- YAML frontmatter (subject, course code, exam_weight, status, tags)
- 5-second TLDR + Lecture Map callout
- Opening `mindmap` of all concepts
- Per-concept blocks (intro → diagram → table → memory hook → exam bullets → worked example)
- Flashcard bank (10–25), cheat sheet, self-test (answers hidden in collapsed callouts)
- Footer with MOC backlink + prev/next lecture links

At the end, the skill **asks** whether to extract atomic concept notes. Reply with concept numbers (e.g. `1, 3, 6`), `all`, or `no`. It then offers to add the lecture to the subject MOC, showing the change first.

### Stage 3 — Optional: lint the new note

Say *"lint my OOAD notes"* to run 16 health checks (YAML, MOC backlink, wikilink count, flashcard count, diagrams, prev/next resolution, naming consistency, formula layout, self-test answers, calculation working, etc.) and get a markdown report. The report ends by offering **interactive auto-fix** for safe issues (`all` / `safe-only` / pick by number).

### Stage 4 — Build out the visual system

Once you have a few lectures + atomic concepts (≥ 5 atomic per subject):

- **Mind Map** — say *"make a canvas for OOAD"*. One left-to-right map per subject: topics → lectures → concepts, each a short text card with a one-line description, ⭐ on exam-likely concepts. You confirm the topic grouping first.
- **Tracker** — say *"make a tracker for OOAD"*. Generates an Obsidian Bases `.base` file: 5 views (all / exam priority / still to revise / done / cards). Update `status:` and `exam_weight:` in lecture YAMLs and the tracker reflects live.

### Stage 5 — Revision

- **Revising with the Mind Map** — drag concept cards into the Confident / Weak / Notes zones at the bottom; fold branches (Collapse Node) to study one lecture at a time.
- **Exam Revision Pack** — *"exam pack for OOAD Lec 3-7"* — consolidates multiple lectures into one document: merged TLDRs, high-frequency concepts, merged cheat sheet, all formulas, exam-likely concepts list, combined self-test, how the concepts connect (each link quoted from your notes) and a study path built from the concepts you say you are unsure of. Open this the night before. *"DM 学习路径"* builds only the connections and the study path.
- **Exam Drill Pack** — *"drill pack for DM"* / *"DM 刷题本"* — answers "what will the exam ask and how do I score": reads past-year papers, quizzes, tutorial and lab questions (plus the lecturer's tips if you paste them), counts question types, compresses the subject into ~3 solving SOPs, and works every question step by step in collapsed callouts with its source. A coverage table lists every source question, worked or to practise. Run it again when you get a past-year paper.
- **Exam Answer Books** — *"DM 答题本"* / *"answer book"* — answers "what do I write in the exam": rewrites an existing Drill Pack into two books (**Concepts** and **Calculation**), each answer in a collapsed box under its question heading (work the question, then click ▸ Answer), with no new content and sourced pitfalls only.

## Other entry points

- **Where does this subject stand?** — *"DM 状态"* / *"status DM"*. Read-only: lecture gaps, which lectures lack atomic notes, MOC and source-coverage gaps, stale revision packs, and up to 3 next steps, each as the phrase to say. *"help"* lists every mode.

- **Backfill atomic notes from old lectures** — *"extract atomic for OOAD"*. Reads existing `.md` lecture notes (no PDF re-processing) and generates atomic concept files retroactively.
- **Fix existing notes** — *"lint and fix my notes"* — runs lint + offers auto-fix in one go.

## Tips

- **YAML matters.** The other modes rely on accurate YAML. Don't edit YAML by hand carelessly — let lint catch issues.
- **Atomic notes are infrastructure.** Skipping atomic extraction is fine for one lecture, but a subject with no atomics gives a sparse canvas and no cross-lecture linking. Run `extract atomic` after the third or fourth lecture to bootstrap.
- **MOC is hand-curated.** After each lecture, GENERATE offers to add one line to the MOC and writes it only after you say yes. If you skip it, lint's C4 check flags the missing entry.
- **Use Style Settings + CSS snippet** for `#level/1` / `#level/2` / `#level/3` concept tag pills — purely cosmetic but makes hierarchy visible at a glance.

## What this skill is NOT for

- **Live writing assistance** — it produces structured notes from given material, not blank-canvas composition.
- **Math derivations** — formulas are extracted; full mathematical proofs aren't generated.
- **Code project management** — for SE projects use a regular task tracker.
- **Replacing your own thinking** — the per-concept template and atomic note structure work best when you read them through and edit. AI is the first draft.
