# Changelog

All notable changes to the lecture-notes skill. Format roughly follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [1.12.5] — 2026-12-30 (worked examples as a step table)

### Changed
- **GENERATE: worked examples are one `Step | Working | Result` table** (question box → Given → table → folded table for long sums → answer box) instead of a run of centred `$$` blocks, which the user found hard to read. Every term is still written out. Self-test answers, drill packs, answer books and lab notes keep their step blocks.
- **GENERATE: matrix examples get one box per step** (whole matrix equation, one entry followed in orange, the other entries folded). A table with one matrix entry per row was tried on ML Lec 04 and rejected.
- **LINT I15** also reads calculations inside table cells and accepts all of these layouts.

### Added
- **GENERATE: use the lecturer's formula.** Check the slides and labs for the formula and the divisor before writing a calculation. This rule was only in DRILL; without it a STAT example used the definitional variance where the lecture uses the shortcut formula.

### Tested
- A fresh agent that saw only the skill and the slides wrote a STAT hypothesis test and a full PCA three times. The first two runs led to clearer rules for steps without a matrix product, for rounding that differs from the slide, and for repeated entries of a symmetric matrix.

## [1.12.4] — 2026-12-23 (full audit)

### Fixed
- **CANVAS: two cards could share one ID**, so an edge pointed at the wrong card. Happened with names that differ only in symbols (`K-Means` / `K-Means++`) and with every name that has no Latin letters. Those names now get a short hash; other IDs are unchanged (ALGO output is byte-identical).
- **CANVAS: concept notes silently missing from the map** when their `parent:` is not a lecture note are now listed. Two lectures with the same number stop the script instead of one being dropped.
- **CANVAS: the "no hand-written description" check** counted a card as described when any description text appeared in it (an empty description made it report 0). It now checks each card, topics included, and lists the names.
- **TRACKER: "Still to revise" put `high` last**, because `exam_weight` was sorted alphabetically. It now sorts by a `weight_rank` formula. Trackers made earlier need the same two edits (the `formulas:` block and that view's sort entry) or a regenerate; the user's six older ones are updated.
- **LINT C5** reads the `source-coverage` record in `%% … %%` as well as `<!-- … -->`, treats `merged:` / `split:` banners as decided, and flags a missing record even when no source text is found. Its banner check takes every slide's title instead of all-caps lines only (96 all-caps matches against 803 distinct titles in 28 DSF / ALGO lectures), and looks for the slide's content in the note before flagging, since 603 of those titles have no heading of their own.
- **LINT C4, STATUS and GENERATE's MOC update** accept a MOC that lists lectures with Dataview, as the shipped MOC template does; before, every lecture counted as missing.
- **LINT** left its own saved reports in scope (the exclusion pattern missed the space in ` - Lint Report.md`), and its scope table left out the lab / tutorial notes that I14 and I15 check.
- **GENERATE** names the heading level of the flashcard, cheat-sheet and self-test sections (`##`), the exact TLDR title, and zero-padded lecture links: other modes look these up. LINT and REVISION also read the `###` headings some older notes have.
- **GENERATE: section banners were described as all-caps lines**, but of 1015 banners recorded in the user's notes only 3 are. Each slide's title is now a candidate banner in any letter case, repeated "cont." titles counted once; the all-caps patterns stay as hints for extracted text that has lost its slide titles.
- **GENERATE and EXTRACT-ATOMIC** add `exam-likely` to an atomic note's `tags:` when the concept's heading in the lecture has it. CANVAS reads that tag for the ⭐, but neither mode said to write it. Existing atomic notes are not backfilled.
- **ANSWER**: where the `[!success]` box goes was stated two ways (last block / top of the answer); now per book. Step numbers in the example fixed.
- **DRILL**: header YAML lists `course_code:`, `title:` and `tags:` (ANSWER copies `course_code:`); the `\text{}` escape rule, which was only in ANSWER, is in its self-check; trigger `考前刷题` added.
- **STATUS** lists drill packs.

### Docs
- README: broken "Modes table" link, vault structure from before v1.7, requirements (Python 3, `pdftoppm`), diagram examples that contradicted the decision table. Workflow image: text updated from v1.3.
- README: the workflow image is redrawn as a flow diagram, one in English and one in Chinese, with text large enough to read at README width. The old one is in `examples/archive/`.
- README: all English first (diagram, how to read it, then the rest), all Chinese in one section at the end; the two used to be mixed at the top.
- `docs/`: removed the `recommended` reply GENERATE never had, and the claim that the MOC is never updated.
- `examples/`: concept headings in the sample note are `###`, as the rules say; the box-plot diagram's outlier limits were wrong (`1.5 × upper quartile` → `Q3 + 1.5 × IQR`); `vault-CLAUDE.md` drops two retired conventions.

## [1.12.3] — 2026-12-22 (full question in the answer books)

### Changed
- **ANSWER self-check: no `\_` or `\%` inside `\text{}`.** MathJax prints the backslash there (DM Test Q39 "benign \%", Q20–22 "min\_sup"); 26 such spots fixed in the DM book and pack.
- **DRILL and ANSWER: working follows the lecturer's layout when the slides show one.** DM Test Q14 listed q, r, s per pair in a sentence; slide 52 puts them in one 2×2 contingency table per pair, and the user checked the book against the slide. The book now has both the column-by-column tally and the slide's 2×2 tables.
- **ANSWER: every question shows the full question.** The books showed only the shortened `###` heading, so a question could be unworkable on its own (Q9: "Variance and SD of 12 salaries" with no salaries listed). Now each heading is followed by `**Question:**` plus the pack's data, options (one per line) and figures, copied verbatim and kept outside the answer box. The self-check asks that someone with only the book can work every question.
- **DRILL: the question asks every part the solution answers.** A slide's follow-up ("What to interpret from the figure?") belongs in the question. DM Test Q9 had dropped it, while the solution answered it.

## [1.12.2] — 2026-12-22 (figures shown, not described)

### Changed
- **DRILL and ANSWER: a question that needs a figure shows the figure.** Before, DRILL retyped questions as text with no screenshots, so a figure became a one-line description ("min 0, Q1 35, …"). The answer books listed only the question heading, so the DM Test PDFs had no histogram, boxplot or heatmap, and the user had to flip back to the slides. Now:
  - DRILL embeds the figure under the question (`![[name.png|440]]` + `*Figure: {source}*`). It comes from the source PDF page (pdftoppm, cropped to the question, slide decoration blanked), else from a notebook output (rerun first: a saved output can be stale), else from the tutorial's own code regenerated, and is captioned as regenerated. Given data tables are retyped as markdown tables.
  - ANSWER copies each question's figures, given tables and the MCQ options named by letter under the `###` heading, outside the box. The self-check now asks that every figure is embedded and matches the numbers the answer reads off it.
  - Validated on DM Test: 5 figures (Lec 02 slides 28, 41; Tutorial 2 Tasks 5, 8; Tutorial 3 §11) and 2 given tables (Lec 02 slide 65, Lec 04 slide 47). The saved Task 8 heatmap in the notebook was stale (|r| ≤ 0.04 against −0.10 from the current code), so both Tutorial 2 plots were regenerated.

## [1.12.1] — 2026-12-22 (scenario template and code in the Concepts book)

### Added
- **ANSWER mode: scenario template and code section in the Concepts book.** Before, the pack's `Code to recognise` table and its scenario SOP stayed only in the Drill Pack, so the answer books had nothing on the code questions and no template for an unseen Part C scenario. Now:
  - `## {Part} — {scenario type}`: a template question whose box holds the scenario SOP as `Step | What to write`, the Variations line and the lecturer's tip, followed by the pack's worked scenario questions (moved, headings unchanged).
  - `## Code to recognise`: the pack's code table split into 5–8 purpose groups (`### C{n}. {purpose} — {call names}`), rows copied verbatim, sourced Common mistake boxes where a lab warning names the call.
  - Validated on DM Test: SOP D + Q42, Q43 under "Part C — KDD scenario"; 24 code calls in 7 groups, every row placed once.

## [1.12] — 2026-12-22 (answer books in collapsible boxes)

### Changed
- **ANSWER mode layout: one collapsible box per question.** The `**keyword**` / `↳` lines with a blank line between every point stretched a 7-step answer over a whole screen, and the Calculation book's `**Formula**` line packed three or four inline formulas joined by `·`, shrinking the fractions. Tested in Obsidian on the DM Test books (22 calculation questions):
  - Each `###` question heading (kept outside, so the outline and heading links still work) is followed by one collapsed `> [!example]- Answer` box: the user works the question, then opens the box. The "Fold all headings and lists" tip is gone.
  - Inside the box: nested `[!success] Answer` (final answer), `[!warning] Common mistake` and `[!tip] Lecturer tip` boxes; split-question cross-links as the box's last line.
  - Calculation: `**Given**` (a table for contingency tables and grouped data) → one short block per `**Step n**` → Answer box. One equation per math line, long substitutions continued with `&=`, `\\[4pt]` row spacing, no `&& \text{Step n}` column (a first try with one aligned block per question and a step column ran off the pane), decisions as plain text, Apriori traces and rule lists as tables. Numbers still copied verbatim from the Drill Pack.
  - Concepts (24 DM questions): one-line points become tables (steps, terms, attribute types, wrong MCQ options, advantage/disadvantage); multi-line points are a bold heading + bullets; a clear verdict (MCQ letter, "Fill, do not drop") sits in a `[!success]` box at the top. Still no Mermaid and no `$$` blocks in Concepts.
- Self-check updated (box layout, calculation spacing); the "no callouts / no `$$` blocks / no tables" checks are gone.

## [1.11] — 2026-12-20 (ANSWER mode)

### Added
- **ANSWER mode** (`modes/answer.md`; triggers `"answer book"`, `"{SUBJECT} 答题本"`, `"答题本"`, `"concept 本"`, `"计算本"`, `"考场写法"`). DRILL answers what the exam asks and how to solve it; ANSWER answers what to write in the exam. It reads an existing `Revision/{SUBJECT} - Drill Pack ({scope}).md` (never overwrites existing answer books — archives superseded copies first) and splits every worked question into two exam-writing answer books:
  - `Revision/{SUBJECT} - Answer Book (Concepts, {scope}).md`: point-form `**keyword**` mini-headings with one or two short `↳` lines (~15 words), official wording kept intact, numbered steps for processes, `**Answer (X) …**` for MCQs, `↳ ✅ / ❌` for advantage/disadvantage pairs; no tables, no Mermaid, no `$$` blocks.
  - `Revision/{SUBJECT} - Answer Book (Calculation, {scope}).md`: `**Given**` → `**Formula**` → `**Step n — {name}**` → `**Answer**`, inline `$…$` math, method-mark substitutions preserved, numbers copied verbatim from the pack, and long term-by-term sums condensed with a link back to the Drill Pack's `## Level …` heading (`Drill Pack Q{n}`).
  - **Open answers, fold by headings:** answers sit directly under `### {n}. …` headings (no `[!check]` callouts) grouped by lecture in lecture order, with a one-line `> [!info]` fold-to-test tip (`Cmd+P → 'Fold all headings and lists'`). Split questions appear under the same pack number in both books and cross-link to each other.
  - **No new content; sourced pitfalls only:** zero new questions, zero recomputed numbers, and `**⚠️ Common mistake**` lines only when backed by the pack's sourced Pitfalls, lecturer tips, or `[!warning]` callouts. Practise-only and Code-to-recognise rows stay in the Drill Pack and are counted in the closing line.
- Validated on DM (CDS6314) Test (`DM - Drill Pack (Test).md`): 43 worked questions → **24 Concepts**, **22 Calculation**, **3 split** (Q3, Q8, Q39; `24 + 22 − 3 = 43`), 10 practise-only and 13 code-only items skipped; 0 errors and 0 warnings in `check_md.py`; all wikilinks and heading anchors resolve; every Calculation number appears verbatim in the Drill Pack.

### Changed
- `SKILL.md` description and router (ANSWER row + DRILL vs ANSWER disambiguation); `modes/status.md` help table and revision outputs; `CLAUDE.md` (9 modes); `README.md` (v1.11, 9 modes in both Chinese and English tables, stale "12 health checks" → 16); `docs/workflow.md` (16 health checks + ANSWER stage); `docs/roadmap.md` (v1.11).

## [1.10] — 2026-12-20 (full working for calculations)

### Changed
- **Calculations show full working** (GENERATE worked examples and self-test answers, DRILL solutions). A DM drill pack wrote `μ = 696/12` without showing how 696 was added up, and `σ² = 44918/12 − 58²` without saying n = 12 or whether the data was a sample. Every calculation now starts with a `**Given**` line (the numbers from the question and the facts that pick the formula: n = 12, "sample" → n − 1), writes the formula in symbols, substitutes with the operation kept (`4550 / (12 − 1)`, then `4550 / 11`), writes out every term of a sum and every term's value (no `…` / `\dots` in a line with numbers; long sums in one `aligned` block, about four terms per line), and ends with the unit and rounding.

### Added
- **LINT I15 — Calculation working**: flags `…` / `\dots` in a numeric line of a `$$` block, and calculations with no `**Given**` line. Not auto-fixable (rewrites are shown as a diff first). LINT now runs 16 checks.

## [1.9] — 2026-12-20 (DRILL mode)

### Added
- **DRILL mode** (`modes/drill.md`; triggers "drill pack", "drill {SUBJECT}", "past year", "刷题本", "考题分析"). REVISION summarises what the lectures say; DRILL answers what the exam asks and how to score. It reads question files (past-year papers, quizzes, tutorial / lab notebooks and PDFs, in-class "Check your understanding" slides, slide calculation examples) and instructor solution files, asks one question about lecturer tips, then writes `Revision/{SUBJECT} - Drill Pack ({scope}).md`:
  - exam header (with a required "No past-year paper" line when none exists), tips map, question-type frequency counted from a source inventory, drill order;
  - a **method card**: the subject as ~3 SOPs (plus one for a dedicated exam part, e.g. a scenario section), step codes like C1–C6, each step linked to its atomic note or lecture heading, with a Variations line;
  - questions in Levels, easiest first, retyped in full; each solution in a collapsed `[!check]-` callout that walks the SOP step codes (unused steps marked "skip"), laid out by question type like v1.8 self-test answers; one source label per solution, and every number run in code first;
  - a "Code to recognise" table when the tips say code isn't written in the exam; a **coverage table** where every source question is worked, listed to practise or sent to the code table; pitfalls only from a marking scheme, the tips or `[!warning]` callouts.
  - `--variants` adds one labelled AI-made variation per question (off by default).
- Validated on DM (CDS6314) Test: 67 source questions (no past-year paper), 44 worked in 43 questions, 10 practise, 13 code; all 81 links resolve; mermaid inside callouts rendered.

### Changed
- `SKILL.md` description and router (REVISION vs DRILL disambiguation); STATUS help table; README, roadmap, workflow.
- `CLAUDE.md` out-of-scope list: DRILL's solutions are derivations of existing questions, not live writing assistance; DRILL has no AI-inferred "check before you hand in" list.

## [1.8] — 2026-12-20 (self-test answers)

### Added
- **Self-test answers, hidden until clicked.** GENERATE used to write 3–5 self-test questions with "no answers", so the user could not check their own. Each `**Qn.**` question is now followed by a collapsed `> [!check]- Answer` callout: the conclusion, the key steps, and a `Source:` line (`note §{Concept}`, `official lab / tutorial answer`, or `AI-derived (checked in Python / R)`). Calculations are run in code before they are written; a question the material can't answer says so instead of guessing. Idea from comparing the skill with a "night-before exam" prompt that marks official vs self-derived answers.
  - The callout type is `[!check]`, not `[!question]`: LINT I6 counts `[!question]-` callouts as flashcards.
  - Questions are `**Qn.**` paragraphs, not a `1.` list: a callout after a list item breaks the list and every item renders as "1.".
- **Answers are laid out by question type** (after a pilot on a real note showed one-paragraph answers were hard to read): `**Answer:**` conclusion first, `*Source:*` last, no paragraph over two lines; calculations as `Step n` + one `$$` per step; comparisons as tables; processes as a `flowchart LR` (subgraphs for more than 5 steps, no back edges, which make mermaid reorder the chart); definitions as bullets. Questions with numbers, distributions or proportions get a code-drawn PNG chart in the note's `media/` folder, embedded in the callout.
- **GENERATE § "Adding answers to an older note"** ("补 self-test 答案 for {SUBJECT}"): edits only the Self-test section of an existing note, keeps the question wording, converts a `1.` list to `**Qn.**`, previews the first note as a diff. Router trigger added.
- **LINT I14 — Self-test answers**: every `**Qn.**` needs a `[!check]-` answer with a `Source:` line; old `1.` lists are flagged once. Not auto-fixable (points to the GENERATE section). LINT now runs 15 checks.

### Changed
- **REVISION § 8** copies each question with its answer callout, still collapsed, renumbered Q1…Qn with the original `[Lec NN Qm]` kept; lectures still without answers are named in the closing line.
- `examples/sample-lecture-note.md` self-test uses the new format.

## [1.7] — 2026-12-20 (lectures in `Lectures/`)

### Changed
- **GENERATE saves lecture notes to `{subject_folder}/Lectures/`** in a vault (creating it if missing). Before, the mode only named the claude.ai download path, so where a lecture landed depended on each vault's own rules; most subjects ended up with lectures mixed in with the MOC and other files at the subject-folder root. If a subject still has lectures at the root, GENERATE saves the new one to `Lectures/` and offers to `git mv` the older ones. Atomic notes go to `{subject_folder}/Concepts/`, one level above `Lectures/`.
- **CANVAS, REVISION, EXTRACT-ATOMIC and TRACKER read lectures from both places** (`Lectures/` and the older root layout) and write `Concepts/`, `Revision/`, `Canvas/` and the tracker relative to the subject folder, never inside `Lectures/`. STATUS already worked this way (v1.6). `scripts/mindmap_canvas.py` also globs `{folder}/Lectures/*.md`.

## [1.6.2] — 2026-12-20 (one formula per block)

### Fixed
- **Formulas ran off the edge of the pane.** GENERATE put two or three formulas side by side in one `$$` block, joined by `\qquad`; REVISION § 6 copied those blocks verbatim. In a normal-width Obsidian pane the line overflowed and the sample-variance formula was cut off (seen in a DM formula sheet, Lec 01–04).
  - GENERATE: one formula per `$$` block under a bold name line; a legend with three or more variables is a bullet list.
  - REVISION § 6: grouped by lecture, then topic; side-by-side source blocks are split into one block each. Every symbol stays verbatim (Boundaries updated to allow only this layout change).
  - LINT: new check **N13. One formula per math block** (safe auto-fix: split at `\qquad`, preview first), so notes generated before this release can be fixed in place. LINT now runs 14 checks.

## [1.6.1] — 2026-12-20 (tracker column names)

### Fixed
- **Tracker column headers showed raw property names** (`title`, `exam_weight`) instead of their `displayName` (`Topic`, `Exam Weight`). In the top-level `properties:` of a `.base`, a note property needs the `note.` prefix or Obsidian ignores its settings; the official help page's example is wrong on this. `templates/subject-tracker-template.base` now writes `note.lecture`, `note.title`, `note.exam_weight`, `note.status`, `note.created`. Seen in Obsidian 1.15.1; source: obsidianmd/obsidian-skills PR #84.

## [1.6] — 2026-12-19 (STATUS mode)

### Added
- **STATUS mode** (`modes/status.md`), read-only. "DM 状态" reports lecture gaps, atomic notes per lecture (and broken `parent:`), lectures missing from the MOC or lacking a `source-coverage` block, Mind Map coverage and Weak-zone cards, stale revision packs (a lecture inside the pack's `range:` missing from `source_lectures:`; `(Full)` / `(Path)` cover every lecture), and the tracker; then up to 3 next steps in a fixed priority order, each written as the phrase to say. "help" prints the mode table; "所有科目状态" gives one row per subject. No script: the facts are YAML fields and filenames. Tested on 7 subjects before release: lecture numbers come from filenames (`05a`, `05-06`), lab/tutorial `parent:` links are not broken, and lectures in a `Lectures/` subfolder find `Concepts/` and the MOC one level up.
- Router: STATUS row, description mentions it, and a rule separating "下一步学什么" (REVISION) from "该做什么" (STATUS).

## [1.5.1] — 2026-12-19 (study path asks the user)

### Fixed
- **REVISION § 10 almost always skipped.** v1.5 ranked by the Weak zone, `status:` and `exam_weight:`. In the maintainer's vault all 79 lecture notes were `status: draft`, 71 were `exam_weight: high` (GENERATE's estimate, not the user's), and the only Mind Map had empty zones. § 10 now asks the user once which concepts they are unsure of, adds Weak-zone cards if any, and orders by `needs` links (all found, not only the 15 shown).
- § 10 cites the lecture's own self-test (`Lec 04 Self-test Q3`), so `(Path)` packs, which have no § 8, still resolve.
- § 3 links only concepts that have an atomic note; others are plain text with their lecture.
- `(Path)` packs get their own intro callout; YAML template adds `course_code`, `title`, `scope`, `status`.
- `revision.md` intro, `docs/workflow.md` and README now describe what REVISION reads and builds.

## [1.5] — 2026-12-19 (connections + study path)

### Added
- **REVISION § 3 — How the concepts connect (关联机制).** Up to 15 concept-to-concept links, each labelled `needs` / `fixes` / `part of` / `vs` and backed by a verbatim sentence from a lecture or atomic note. Cross-lecture links first. Fills the gap left by `Related concepts`, which says only *that* two concepts are related.
- **REVISION § 10 — Study path (行动路径).** Up to 8 ordered steps built from signals already in the vault: the Mind Map's ⚠️ Weak / ✅ Confident zones, lecture `status:`, `exam_weight:`, with `needs` prerequisites pulled in front and atomic `level:` breaking ties. Each step points at an existing worked example or self-test question.
- `(Path)` scope: "学习路径" / "study path" / "下一步学什么" builds only §3 and §10.

### Changed
- REVISION sections renumbered 1–10; `--flashcards` now toggles § 7.

## [1.4] — 2026-10-14 (canvas rework)

### Changed
- **CANVAS rewritten as one subject Mind Map.** Left-to-right tree (root → topics → lectures → concepts), split across both sides of the root. Every card is a `text` node: linked title, tag line (`#level/N`, ⭐ for exam-likely), and a hand-written 3–8 word description. Tree edges only. Confident / Weak / Notes zones kept.
- Topic grouping is proposed to the user before generating; topics + descriptions are stored in a `{SUBJECT} - Mind Map.json` sidecar so re-runs keep them.

### Added
- `scripts/mindmap_canvas.py` — builds the canvas from lecture + concept notes (`parent:` field), and reports overlaps, unresolved links and cards missing a description.

### Removed
- Knowledge Map and Exam Map variants, per-lecture canvases, `file` nodes, dotted cross-reference edges.

### Fixed
- **P1 canvas lag.** Root cause: `file` nodes render the whole note (Mermaid included). ALGO Exam Map: 88 embeds, ~9,600 lines, 168 diagrams, 478 edges → Mind Map: 104 text cards, 100 edges, 139 KB → 46 KB.

## [1.3] — 2026-05-31 (feature-complete milestone)

### Added
- **MOC auto-update in GENERATE** — After saving a lecture (and any chosen atomic notes), the skill locates `{SUBJECT} - MOC.md`, finds the lecture list section, plans an insertion in lecture-number order, shows a unified-diff preview, and only writes after explicit `yes`. Eliminates the most common LINT C4 finding ("lecture missing from MOC") for new lectures generated through the skill. Safe-by-design: skips MOCs with complex layouts (Dataview blocks, mixed lists), never touches custom user-curated sections, never overwrites.
- **Atomic note worked-example boost** — Atomic concept notes now include block 6 (worked example) from the source lecture's 6-block in addition to intro + diagram + key points. An atomic note opened in isolation now shows both *what it is* and *how it actually runs* — usable for cross-lecture revision without bouncing back to the lecture. Applies in both GENERATE's opt-in atomic extraction and EXTRACT-ATOMIC backfill.
- **Style Settings variable expansion** in `styles/concept-levels.css` — added pill text color, vertical padding, font size, font weight, letter spacing, border width / style / color, drop shadow (none / subtle / medium / strong), uppercase toggle. Existing color + radius + horizontal padding variables retained. All exposed in the Style Settings plugin UI.

### Changed
- `modes/generate.md`: new "After atomic extraction: offer MOC auto-update" section at the end; atomic-extraction body description updated to spell out the new 4-section structure (intro / diagram / key points / **worked example** / mentioned in / related concepts).
- `modes/extract-atomic.md`: extraction procedure step 2 now extracts blocks 1, 2, and 6 (was 1 and 2). Atomic note template gains a `## Worked example` section.

### Roadmap
- This release closes out the planned v1.3 scope (MOC auto-update + atomic quality + Style Settings expansion). v1.3 is the **feature-complete milestone**; beyond this the skill enters maintenance mode (bug fixes, new content-type rules as users hit new subjects, trigger-phrase additions). See `docs/roadmap.md` for the explicit out-of-scope list.

## [1.2.1] — 2026-05-31

### Added
- **Dotted weak-edge style** in Canvas via Advanced Canvas plugin `styleAttributes.path = "dotted"`. Visually separates `parent/containment` strong edges from `wikilink cross-reference` weak edges.
- Bases tracker template syntax fix: drop the `file.` prefix from frontmatter property references (Bases treats `file.*` as built-in File props, not YAML).

### Changed
- `modes/canvas.md`: spec out the dotted-line behaviour as part of CANVAS mode rules, with full JSON example.
- `README.md`: mark Advanced Canvas as the dotted-line provider.

## [1.2] — 2026-05-31

### Added
- **`modes/tracker.md`** — Obsidian Bases database view generator. Universal `.base` template (`templates/subject-tracker-template.base`); AI auto-substitutes the subject code based on user input.
- **`modes/extract-atomic.md`** — Backfill atomic concept notes from existing lecture notes without re-processing PDFs. Candidate detection filters trivial single-mention concepts.
- **CANVAS Exam Map variant** — Filters Knowledge Map to `exam_weight: high` only; adds bottom-row Confident / Weak / Notes annotation zones for drag-and-drop revision.
- **Interactive Lint auto-fix** — After delivering the lint report, offers `all` / `safe-only` / pick-by-number fixes with preview diff before applying.
- **`styles/concept-levels.css`** — Pill styling for `#level/1` (purple), `#level/2` (blue), `#level/3` (red) tags, with Chinese aliases (`#一级` / `#二级` / `#三级`). Includes `@settings` block for the Style Settings plugin.

### Changed
- Router (`SKILL.md`) description extended with TRACKER + EXTRACT-ATOMIC + Exam Map keywords.
- README: replaced "stubs" disclaimer with full mode reference table; added Recommended Plugins section.

## [1.1.1] — 2026-05-30

### Fixed
- **revision-mode formula extraction**: tightened regex to require explicit LaTeX markers (`\frac`, `\sum`, `_`, `^`, Greek letters, etc.) so prose patterns like `$80k but median = $58k` no longer get swept up as math.
- **canvas-mode pre-flight**: the `< 5 atomic` warning must actually stop and ask for user confirmation in chat instead of silently proceeding.
- **canvas-mode MOC-absent handling**: when no `{SUBJECT} - MOC.md` exists in scope, use a text placeholder node instead of failing.
- **generate-mode atomic parent rule**: `parent:` field must reference the **exact filename** of the just-saved lecture (with any `(new)` or other suffix), not a guessed cleaner version.

## [1.1] — 2026-05-30

### Added
- **Router + modes architecture**: `SKILL.md` becomes a 30-line dispatcher; rules live in `modes/{generate,lint,canvas,revision}.md`. Future modes added by creating a file + adding a router row.
- **LINT mode** (real implementation, not stub) — 12 health checks, scope auto-detection, 3-layer prev/next link check with git history support, chat report + optional save-to-file.
- **CANVAS mode** (real implementation) — Knowledge Map variant: hierarchical subject-level `.canvas` with MOC + lectures + atomic concepts, strong / weak edges, color coding by exam_weight.
- **REVISION mode** (real implementation) — Multi-lecture exam revision pack with TLDR roll-up, high-frequency concepts, merged cheat sheet, exam-likely list, formulas, combined self-test.
- **Content-type conventions** replace subject-keyed domain rules — works for humanities, medicine, history, law, in addition to CS/sciences.
- **Opt-in atomic concept-note extraction** at the end of GENERATE.

### Changed
- Skill packaging from single `.skill` bundle to **Claude Code folder format**.
- README: rewritten for Claude Code installation + expanded feature list.

## [1.0] — 2026-05-20

### Added
- Initial single-file `lecture-notes.skill` bundle for claude.ai upload.
- 6-block per-concept template, YAML frontmatter, Mermaid diagram selection by concept type, flashcard bank, mini cheat sheet, self-test, anti-import rule, subject-keyed domain conventions (OOAD / SE / Stats-DS-ML / Algo).
- Universal `subject-MOC-template.md` with Dataview queries.
