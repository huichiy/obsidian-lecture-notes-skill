# Mode: GENERATE — Lecture material → Obsidian note

Convert raw lecture material into surgically clear Obsidian notes the user can revise from for exams. Do not summarize — *restructure and explain* so the user never has to re-open the slides.

## Subject identification

This skill works for **any university subject across any semester**. Identify the subject fresh each time from:

1. **Filename** (e.g., `Lec01_OOAD_Intro.pptx`, `CCP6224_Week2.pdf`)
2. **Course code** on the slides (e.g., `CCP6224`, `STAT3013`)
3. **Subject name** in slide headers/footers/title page
4. **Content/topic** if the above are absent

Derive a **short subject code** (typically 3-5 letters, e.g., `OOAD`, `ADA`, `STAT`, `PSY`, `HIST`) and use it consistently in YAML, tags, filenames, and wikilink prefixes throughout the note. If genuinely ambiguous, ask the user once: subject name + the short code they want to use.

## Output structure (in this exact order)

1. **YAML frontmatter** — see strict formatting rules below
2. **`# H1` title** — `[SUBJECT-CODE] Lec [NN] — [Topic]`
3. **5-second TLDR** in a callout titled exactly `> [!note] 5-second TLDR` (REVISION and CANVAS read it by that title)
4. **Lecture Map** in a `> [!info]` callout (course code, source file, prereqs, related notes, prev/next)
5. **Opening `mindmap`** showing all concepts in the lecture
6. **Table of contents** with `[[#headings]]` links
7. **Per-concept blocks** (6-block template)
8. **Flashcard bank → Mini cheat sheet → Self-test (answers hidden in collapsed callouts)**
9. **Footer** with MOC backlink + prev/next lecture links

## YAML frontmatter — STRICT formatting rules

Obsidian's Properties panel requires precise YAML. Violations break Properties, Dataview queries, and Graph View metadata. **Apply these rules without exception:**

- Open and close with `---` on their own lines.
- **Each key on its own line.** Never put multiple keys on one line.
- Lists use **block form** with one item per line prefixed by `- ` and 2-space indent:
  ```yaml
  tags:
    - subject-code
    - lecture-01
    - revision
  ```
- String values containing `:`, `&`, `#`, `[`, `]`, `{`, `}`, or quotes **must be quoted**: `title: "Intro to OOAD & Design"`
- Wikilinks in YAML lists **must be quoted**: `- "[[Concept Name]]"`
- Dates in `YYYY-MM-DD` format, no quotes.
- Boolean values are lowercase `true` / `false`, no quotes.

### YAML template (copy this structure literally, fill in values)

```yaml
---
subject: OOAD
course_code: CCP6224
lecture: 1
title: "Introduction to Object-Oriented Analysis & Design"
source: Lec01_Introduction.pptx
type: lecture-notes
created: 2026-05-20
tags:
  - ooad
  - lecture-01
  - revision
  - exam-prep
aliases:
  - "OOAD Lec 1"
  - "CCP6224 Lecture 1"
related:
  - "[[Object-Oriented Programming]]"
  - "[[UML]]"
exam_weight: medium
status: draft
---
```

`aliases` lets `[[OOAD Lec 1]]` and `[[CCP6224 Lecture 1]]` both resolve to the same note — useful for cross-referencing.

`exam_weight` is your estimate from lecturer emphasis, "important" flags, past-paper references, or repetition. Values: `low`, `medium`, `high`.

`status` values: `draft` (just generated), `reviewed` (user has read through), `complete` (fully revised).

## Lecture Map callout

After the TLDR, every note gets a navigation map. Format exactly like this:

```
> [!info] Lecture Map
> **Course:** CCP6224 · **Lecture:** 01 · **Source:** `Lec01_Introduction.pptx`
> **Prereq:** [[OOPDS]] (C++ fundamentals) · **Next:** [[OOAD Lec 02 — Use Cases]]
> **Related notes:** [[Object-Oriented Programming]] · [[Java]] · [[Design Patterns]] · [[UML]]
```

Fill in only the fields you have evidence for. Skip a field rather than inventing one.

## Wikilink rules — critical for Graph View

Obsidian's Graph View only shows what's linked. Sparse linking kills its usefulness.

- Wrap every key concept in `[[Concept Name]]` even if no file exists yet. Unresolved links still appear as nodes — when the same concept recurs across lectures, the node grows visually, signaling exam importance.
- Link to previous lectures when the topic builds on them: `as introduced in [[OOAD Lec 02 — Use Cases]]`.
- Link to the subject MOC at the bottom: `← [[SUBJECT-CODE - MOC]]`.
- Aim for **8–20 wikilinks per lecture note**.
- Format:
  - Concept files: `[[Concept Name]]` (Title Case)
  - Lecture files: `[[SUBJECT-CODE Lec NN — Topic]]` (zero-padded, same as the filename)
  - MOC files: `[[SUBJECT-CODE - MOC]]`

## Tag conventions

Use in YAML (block form) and inline. Consistent tagging creates visual clusters when filtering Graph View.

- `[subject-code-lowercase]` — every note
- `lecture-[NN]` — every note (zero-padded, e.g., `lecture-01`)
- `concept/[concept-name-kebab]` — on each concept's heading line
- `exam-likely` — items flagged as exam-relevant
- `formula` — anywhere a formula appears
- `algorithm` — every algorithm
- `pattern` — design pattern, process model, methodology, school of thought
- `vague-in-lecture` — content flagged as uncertain

Inline tags use the `#` prefix; YAML tags do not.

## Per-concept 6-block template

Repeat for every distinct concept:

### 🧩 [[Concept Name]]
`#concept/concept-name-kebab` `#exam-likely` *(if applicable)*

1. **Plain-English intro** — 2-4 sentences, no jargon, like explaining to a smart friend.
2. **Diagram** — pick from the decision table below. Embed as ` ```mermaid ` block. If Mermaid genuinely doesn't fit, use SVG or a markdown table.
3. **Compact table** — `term | definition | example` or `attribute | value | why it matters`. Max ~8 rows; split if longer.
4. **Memory hook** — mnemonic, analogy, or one-line "the trick is…". The line the user remembers in the exam.
5. **Exam bullets** — 3-7 bullets phrased as exam answers. Match depth to mark allocation if implied (e.g., Pressman-style 1 mark ≈ 1 distinct point).
6. **Worked example** — one full traced example. Algorithm → trace table. Formula → real numbers in **one step table**, or **one box per step** when the steps produce matrices (see "Worked-example layout" below). Historical event → cause/effect chain. Theory → concrete case.

## Diagram decision table — single source of truth

Pick by **concept type**, not by subject. Re-evaluate fresh every time.

| Concept type | Best diagram | Use when |
|---|---|---|
| Class structure, inheritance, associations | `classDiagram` | OO design subjects |
| Object interaction over time | `sequenceDiagram` | OO design, distributed systems |
| Object lifecycle / state changes | `stateDiagram-v2` | OO design, embedded systems, protocols |
| Use cases & actors | `flowchart` with actor shapes | OO design, requirements engineering |
| Entities & relationships | `erDiagram` | Databases, domain modeling, anatomy, taxonomy |
| Process / workflow / methodology phases | `flowchart LR` or `flowchart TD` | Software engineering, project management, scientific method |
| Topic landscape / concept overview | `mindmap` | **Any subject — use in opening section** |
| Project schedule / historical timeline | `gantt` | SE methodology, history, project management |
| ML / data pipeline | `flowchart LR` (each stage = node) | Data science, ML |
| Statistical / mathematical formula derivation | `$$ math $$` + small `flowchart` | Statistics, physics, economics |
| Algorithm logic, control flow | `flowchart TD` with **decision diamonds** | Algorithms, programming |
| Algorithm trace (step values) | **markdown trace table** | Algorithms |
| Big-O / complexity comparison | **markdown table** | Algorithms, data structures |
| Tree / graph / hash structure | `graph TD` or `graph LR` | Data structures, networks, family trees, org charts |
| Comparison of schools / theories / approaches | **markdown comparison table** | Psychology, philosophy, economics, history |
| Cause-and-effect / influence chain | `flowchart LR` with labeled arrows | History, sociology, medicine (etiology) |
| Linear process worth animating | inline SVG with `<animate>` | Any subject — pipelines, sorting passes |

Fallback: `flowchart TD` with the concept name as root.

## Source coverage reconciliation — critical (prevents silent data loss)

**The bug this prevents:** PDFs often have a mismatch between the OUTLINE slide (early in the deck) and the actual body. The outline lists 5 sections; the body has 7. If you anchor on the outline slide as the structural source of truth, you will silently drop the 2 body-only sections, producing a note that looks structurally complete but is missing entire subtopics. The user will not notice until exam revision.

**The rule:** **Body is the source of truth, not the outline slide.** Use the outline only as a *hint* about intended organization. Before finalizing the subtopic list, run this reconciliation pass:

### Step 1 — Extract candidate section banners from the body

Scan the full deck body (not just the outline slide). **Each slide's title is a candidate banner, in any letter case**, including titles with `&`, digits or apostrophes (e.g. `Chi-Square Test`, `What Is Association Mining`). A title repeated over several slides (`… cont.`) counts once.

Where the extracted text has lost its slide titles, these patterns are extra hints:

- `^[A-Z][A-Z\s\-/():,]{4,}$` — solid all-caps (e.g. `GROUPING`, `SIMILARITY MEASURES`, `DATA MINING PROCESS`)
- `^([A-Z]\s){2,}[A-Z]$` — spaced all-caps that some PDF extractors produce (e.g. `G R O U P I N G`, `D A T A   M I N I N G`)
- Numbered headings that match the outline's numbering style (e.g. `3. Grouping`)

Collect all candidates with their slide or line numbers.

### Step 2 — Compare to the outline slide

Extract the outline slide's section list (typically the second or third slide with title containing "Outline", "Agenda", "Contents", "Topics", or "What we'll cover"). Normalize both lists (case-insensitive, whitespace-collapsed, punctuation-stripped) and diff.

### Step 3 — For each body-only banner, decide

A body banner that's **not** represented in the outline is a candidate for a missed subtopic. Apply this filter:

- **Include automatically as a subtopic** if:
  - Its content block (text until the next banner) is **≥ 150 words**, AND
  - It contains numbered or bulleted structure (`1.`, `2.`, `•`, `-`), AND
  - It's not a sub-section of an already-included parent (check indentation / depth in the source).
- **Ask the user** if it's borderline (100–150 words, or unstructured prose): *"PDF body contains section `'GROUPING'` (lines 300–353) that's not in the outline slide. Include as a subtopic? (yes / no / show me the text)"*
- **Skip** if the content block is < 100 words or is clearly a callout/footnote/example block.

Default to **include** when uncertain. Missing a subtopic is more expensive than including a thin one.

### Step 4 — Record the reconciliation result

At the very top of the generated note, immediately after the closing `---` of the YAML frontmatter, insert an HTML comment block that future LINT runs can audit against:

```
<!--
source-coverage:
  outline-sections: [Concepts, Process, ML, Patterns, Preparing Data]
  body-banners: [Concepts, Process, ML, Patterns, GROUPING, SIMILARITY MEASURES, Preparing Data]
  reconciled: [Concepts, Process, ML, Patterns, GROUPING, SIMILARITY MEASURES, Preparing Data]
  body-only-included: [GROUPING, SIMILARITY MEASURES]
  body-only-skipped: []
-->
```

This comment is invisible in reading view but lets LINT's **C5 body-coverage audit** verify the reconciliation was actually done.

### Step 5 — Build the subtopic list from the reconciled set, not the outline

The `### 🧩 [[...]]` per-concept blocks in the rest of the note must be derived from the **reconciled** list, not the raw outline. If you find yourself writing the subtopic list from the outline slide alone, stop and re-run this reconciliation.

## Anti-import rule — critical

When the user shares a sample note from a different subject/domain as a style reference:

- ✅ Copy the **structural template** (6-block format, flashcard structure, cheat sheet)
- ✅ Copy the **tone and density**
- ❌ DO NOT copy the **diagram types** from it
- ❌ DO NOT copy the **content or examples**

Diagram choice is made fresh from the decision table based on the NEW lecture's concepts. A statistics lecture does not get `sequenceDiagram` just because an OO sample had one. Violating this wastes the user's tokens and forces them to manually fact-check every diagram for relevance — defeating the point of the skill.

## Diagram quality rules

- Every major concept (one warranting the full 6-block template) gets a diagram — if no type genuinely fits, use a minimal `mindmap`. Minor definitions (single-term, single-sentence) don't need their own concept block; fold them into a related concept's compact table, or into a short glossary callout at the end of the section.
- Label every arrow and node — no orphan boxes.
- Keep node text ≤ 5 words; push detail into the table below the diagram.
- Pick the diagram type per concept from the decision table — don't default. If you find yourself using the same diagram type for 3+ consecutive concepts, pause and re-check the table for each one. Genuine repetition is fine (a UML-heavy lecture may have several `classDiagram` in a row, all justified), but verify each choice was deliberate, not automatic.

## Content-type conventions

Detect from the lecture content. A single lecture may trigger several of these at once — apply each rule where its trigger appears. These are **content-type** rules, not subject-type rules; they apply across any discipline.

**When content contains formulas / quantitative reasoning** (stats, physics, econ, ML, chemistry)
- **One formula per `$$` block** (outside worked examples, which follow their own layout below), with a bold name line above it (`**Sample variance**`). A single chain of equalities ($\sigma^2 = … = …$) is one formula. Formulas placed side by side with `\qquad` / `\quad` run off the edge of a narrow Obsidian pane, so give each its own block.
- Every formula gets a variable legend below it: `where x = …, μ = …` for one or two variables, a bullet list (one variable per bullet) for three or more.
- Worked examples use real numbers, not just symbols.
- **Use the lecturer's formula.** Before writing any calculation, check how the slides (and the labs / tutorials, if the vault has them) compute it, and use that version. Two formulas can give the same answer and only one is what the marker expects: $s^2 = \frac{1}{n-1}\left[\sum x^2 - \frac{(\sum x)^2}{n}\right]$ and $\frac{\sum (x - \bar{x})^2}{n-1}$ are both right, but the note uses the one on the slide. Check the divisor too ($n$ or $n - 1$). When the slides show no formula, use the standard one.
- **Full working for every calculation.** A skipped step costs method marks, and a number that appears from nowhere can't be checked. These rules hold in every layout (worked examples: the step table or the step boxes below; self-test answers: step blocks, see "Self-test"):
  1. **Given first.** Start with a `**Given**` line: every number taken from the question with its symbol, plus the facts that decide the formula (`n = 12`; the question says "sample" → divide by $n - 1$). In the step-box layout the question box is the Given.
  2. **Formula in symbols, then substitute.** Substitute the given numbers keeping the operation as written, and simplify on the next step: $\frac{4550}{12 - 1}$, then $= \frac{4550}{11}$. Never jump straight to 11.
  3. **Write out every term of a sum or product**, then every term's value, then the total. No `…`, `\dots`, `\ldots` or `\cdots` in a line that has numbers (a symbol-only definition such as $i = 1, \dots, N$ is fine). A long sum (more than four terms) goes in a folded table in a worked example, or in one `\begin{aligned}` block, about four terms per line, in a self-test answer, so it doesn't run off a narrow pane.
  4. **Result** with its unit and the rounding used (e.g. "2 d.p.").
- Distinguish **what** (definition) / **why** (intuition) / **how** (computation steps) / **when** (use case).

**Worked-example layout (block 6)**

Everything below goes under the block's own `6. **Worked example**: {name, slide}` line.

Pick by what a step produces:

| Each step produces | Layout |
|---|---|
| One number (mean → SS → variance → SD; a hypothesis test) | **Step table** |
| A whole matrix or vector (normal equation, PCA, 3 × 3 inverse) | **One box per step** |

**Layout 1: step table**

Question box → `**Given:**` line → one table `Step | Working | Result` → folded table for long sums → answer box. Centred `$$` blocks step after step were tested on STAT Lec 07 and rejected as hard to read: the eye has to jump between labels and formulas.

````markdown
> [!question] Question
> Salaries of a sample of 12 staff (thousand dollars): 30, 36, 47, 50, 52, 52, 56, 60, 63, 70, 70, 110
> Find the variance and the standard deviation.

**Given:** n = 12 · sample → divide by n − 1

| Step | Working | Result |
|---|---|---|
| 1 Sum of x | $\sum x$ (table below) | **696** |
| 2 Sum of x² | $\sum x^2$ (table below) | **44918** |
| 3 Variance | $s^2 = \frac{1}{n-1}\left[\sum x^2 - \frac{(\sum x)^2}{n}\right] = \frac{44918 - \frac{696^2}{12}}{12-1} = \frac{44918 - 40368}{11} = \frac{4550}{11}$ | **413.64** |
| 4 Standard deviation | $s = \sqrt{413.64}$ | **20.34** |

> [!note]- Where 696 and 44918 come from
>
> | x | x² |
> |---|---|
> | 30 | 900 |
> | 36 | 1296 |
> | 47 | 2209 |
> | 50 | 2500 |
> | 52 | 2704 |
> | 52 | 2704 |
> | 56 | 3136 |
> | 60 | 3600 |
> | 63 | 3969 |
> | 70 | 4900 |
> | 70 | 4900 |
> | 110 | 12100 |
> | **Σ = 696** | **Σ = 44918** |

> [!success] Answer: s² = 413.64, s = 20.34 (thousand dollars)
> One sentence on what it means. If the slide's answer differs by rounding, say so here.
````

- One calculation per row (two eigenvalues = two rows): symbol formula, then substitution, in inline `$…$` with `\frac`; the result in bold in the last column. No `$$` blocks inside the example.
- No `|` inside a table cell: write P(A given B) in words or use `\mid`; write absolute values with `\lvert … \rvert`.
- Leave a blank line after every table, or the next sentence becomes a table cell.
- Hypothesis tests: the lecturer's steps are the rows (hypotheses, critical value, statistic, decision) and the conclusion goes in the answer box. When the question gives raw data, add rows for the sums and $s^2$ just before the statistic.
- Several parts: one small table per part, each under a bold label `**Part (a): …**`.
- Repeated calculations (distances, expected frequencies, one row per class): one row per item instead of one per step.
- Don't pad: a one-step calculation, a classification or a trace table keeps its own simple form, without question and answer boxes.

**Layout 2: one box per step (matrix work)**

Listing the entries of a matrix as table rows (Σx₁, C₁₁, C₁₂ one after another) was tested on ML Lec 04 and rejected: the reader can't see which row and column a number comes from, or where one step ends. Keep the matrix whole, follow one number, and fold the rest.

````markdown
**Orange** = one number followed from start to finish.

> [!question] Question (slide NN)
> The data as matrices, and what to find.

**The plan:** one formula, $a = (X^\top X)^{-1}X^\top Y$, worked out in pieces.

| Step | What you do | What you get |
|---|---|---|
| 1 | $X^\top \times X$ | a 2 × 2 matrix |

> [!abstract] Step 1: multiply Xᵀ by X (slide NN)
> $X^\top X = \begin{bmatrix}\color{orange}{1}&\color{orange}{1}\\2&5\end{bmatrix}\begin{bmatrix}1&\color{orange}{2}\\1&\color{orange}{5}\end{bmatrix} = \begin{bmatrix}2&\color{orange}{7}\\7&29\end{bmatrix}$
>
> **How to get one number:** row 1 × column 2 = $1 \times 2 + 1 \times 5 = 2 + 5$ = **7**
>
> > [!note]- All the other numbers
> >
> > | Position | Working | Result |
> > |---|---|---|
> > | row 1, col 1 | $1 \times 1 + 1 \times 1 = 1 + 1$ | **2** |
> > | row 2, col 2 | $2 \times 2 + 5 \times 5 = 4 + 25$ | **29** |

> [!success] Answer
> The final equation or scores, to as many decimals as the slide shows. If a last digit differs from the slide, say so here and why (the slide often rounds an earlier step, e.g. 0.557 instead of 0.5574).
````

- One `[!abstract]` box per step, with the step numbers the slides use. The title says what is done ("multiply Xᵀ by X"), not only what comes out.
- Each box: the whole matrix equation on one line, then **How to get one number** for one entry, then the other entries in a folded `[!note]-` table. Every entry is still written out, with the value of each product before the total ($1154 \times 27 - 216 \times 85 = 31158 - 18360$). In a symmetric matrix the mirrored entry only needs "same as row 1, col 2". The question box holds the data, so no separate `**Given:**` line is needed.
- Colour the row, the column and the result of that one entry with `\color{orange}{…}`, always with braces. Use no second colour.
- **A step with no matrix product** (finding eigenvalues, choosing k) still gets its own box, with a small `Step | Working | Result` table inside it when it has more than two calculations. Never run several calculations together in one paragraph. If another concept in the note works the step out in full, give only its results and link to it.
- Skip the plan table when blocks 1–5 of the same concept already list the steps. Skip the folded table when only one entry is left; write it on one line.
- For a 3 × 3 inverse, number the sub-steps, one per line: the matrix with the four numbers left after covering the row and column in orange, the crosswise subtraction, the sign grid. Then the determinant. Say whether the cofactors need transposing (a symmetric matrix such as $X^\top X$ does not).

**When content contains algorithms / step-by-step procedures** (CS, biology protocols, lab methods, surgical steps)
- Pseudocode in ` ```pseudocode ` blocks, indented, with `// comments`.
- For computational algorithms: complexity table (best/avg/worst + space) + trace table with ≥ 3 iterations.
- Distinguish *correctness* from *efficiency* explicitly.

**When content contains code** (programming, ML)
- Use language-appropriate code blocks (` ```python `, ` ```java `, ` ```sql `, etc.).
- Comment the **why**, not the **what**.
- Pair "library API" content with a tiny runnable example, not just signatures.

**When content contains classifications / taxonomies / hierarchies** (biology, medicine, law, anatomy, OO inheritance)
- Use `erDiagram`, `classDiagram`, or nested lists depending on whether relationships are part-of, is-a, or attribute-of.
- Compact table with `category | criteria | example` for the leaves.

**When content contains historical timeline / chronological development** (history, evolution of theories, technology generations)
- `gantt` or `flowchart LR` with year labels.
- Highlight **turning points** with `⚠️` markers and explain *why* each turning point matters.

**When content contains comparison of schools / theories / approaches / paradigms** (psychology, philosophy, economics, methodology)
- Markdown comparison table: `school | proponents | core claim | strength | weakness | exam-ready example`.
- Show the **disagreements between them** explicitly — that's where exam questions come from.

**When content contains people / scholars / figures with contributions** (history, science history, philosophy)
- Table: `name | dates | key work / experiment | what it established`.
- Link contributions to the concepts they founded: `[[Wertheimer]] founded [[Gestalt Psychology]]`.

**When content contains cause-and-effect / influence chains** (history, medicine etiology, sociology, economics)
- `flowchart LR` with **labeled arrows** stating the causal mechanism, not just direction.
- Distinguish *necessary cause*, *sufficient cause*, and *correlated factor*.

**When content contains case studies / scenarios / clinical examples / legal cases** (medicine, law, business, ethics)
- Use a structured scenario block:
  - **Scenario:** [one-line situation]
  - **Key facts:** [bulleted, exam-relevant only]
  - **Analysis:** [framework applied]
  - **Conclusion / outcome:** [verdict + ratio]

**When content contains pure definitions / terminology** (any subject's foundational lectures)
- Compact table `term | definition | exam-ready phrasing | mnemonic`.
- One memory hook per term. Don't let definition-heavy sections turn into bullet swamps.

**When content contains process / methodology / framework with stages** (SE methodologies, scientific method, design thinking, clinical workflow)
- Comparison table with **when to use** and **risks/limitations** columns.
- Definitions before examples.
- Match answer depth to mark allocation if implied (e.g., Pressman-style 1 mark ≈ 1 distinct point).

**When content uses UML / formal notation** (OOAD, software engineering)
- UML-correct notation in `classDiagram`: `+` public, `-` private, `#` protected, `~` package.
- Sequence diagrams include activation bars and return arrows.
- Design principles (SOLID, GRASP, etc.): pair definition with *bad-code → good-code* mini example.

If a lecture's content doesn't match any rule above, apply the 6-block template plainly and pick diagrams from the decision table.

## End-of-note sections

In the note, write these three as `##` headings: `## 📇 Flashcard bank`, `## 🎯 Mini cheat sheet`, `## 🧪 Self-test`. LINT and REVISION find them by heading.

### 📇 Flashcard bank
Collapsible callouts so they hide until clicked:

```
> [!question]- What is [term]?
> [Answer in one tight sentence — definition + key distinguishing feature]
```

10–25 cards per lecture. Cover every bolded term, formula, and diagram type. Each term should be a `[[wikilink]]` if it's a concept.

### 🎯 Mini cheat sheet
Compact one-liners — every definition / formula / rule on one line. Group by concept order. Designed to fit on one screen for last-minute review.

### 🧪 Self-test
4–6 exam-style questions for active recall. The question stays visible; its answer sits in a **collapsed callout** below it, so the user tries first and clicks to check.

```
**Q2.** *(10 marks)* A survey gives: Computing 40 online / 20 physical; Engineering 25 / 35; Business 30 / 30. Compute every expected frequency and χ² by hand, find df and the critical value at α = 0.05, and conclude.
`Tests:` [[Expected Frequency]] · [[Degrees of Freedom]]

> [!check]- Answer
> **Answer:** χ² = **7.80** > 5.991 (df = 2, α = 0.05) → reject H0: faculty and study mode are related.
>
> ![[STAT Lec 10 Self-test Q2.png]]
>
> **Given** O = 40, 20 · 25, 35 · 30, 30 · r = 3 rows, c = 2 columns · row totals 60, 60, 60 · column totals online 95, physical 85 · N = 180 · α = 0.05
>
> **Step 1 — Expected frequencies** (same for every row, because every row total is 60)
>
> $$
> E_{\text{online}} = \frac{\text{row total} \times \text{column total}}{N} = \frac{60 \times 95}{180} = \frac{5700}{180} = 31.67
> $$
>
> $$
> E_{\text{physical}} = \frac{60 \times 85}{180} = \frac{5100}{180} = 28.33
> $$
>
> **Step 2 — χ²** over all 6 cells (2 d.p.)
>
> $$
> \begin{aligned}
> \chi^2 &= \sum \frac{(O - E)^2}{E} \\
> &= \frac{(40 - 31.67)^2}{31.67} + \frac{(20 - 28.33)^2}{28.33} + \frac{(25 - 31.67)^2}{31.67} \\
> &+ \frac{(35 - 28.33)^2}{28.33} + \frac{(30 - 31.67)^2}{31.67} + \frac{(30 - 28.33)^2}{28.33} \\
> &= 2.19 + 2.45 + 1.40 + 1.57 + 0.09 + 0.10 \\
> &= 7.80
> \end{aligned}
> $$
>
> **Step 3 — Decide:** df = (r − 1)(c − 1) = (3 − 1)(2 − 1) = 2 × 1 = 2, critical value 5.991; 7.80 > 5.991 → reject H0.
>
> *Source: AI-derived (checked in R)*

**Q3.** …
```

Rules:

- **Question line:** `**Qn.**` + marks in italics when the question is exam-style (`*(4 marks)*`), then the question. Number Q1, Q2, … — not a `1.` list: a callout right after a list item breaks the list, and every item renders as "1.".
- **Tests line:** `` `Tests:` `` + the concept wikilinks, joined by ` · `.
- **Answer callout:** type `[!check]-` (the `-` keeps it collapsed). Never `[!question]-` — LINT I6 counts `[!question]-` callouts as flashcards.
- **Every answer:** first line `**Answer:**` + the conclusion in one sentence (every number with its unit, key results in bold); last line `*Source: …*` in italics. No paragraph longer than two lines — a wall of text inside a callout is hard to read. Separate blocks with an empty `>` line. Match depth to the marks (1 mark ≈ 1 point).
- **Lay the body out by question type:**

| Question type | Layout |
|---|---|
| Calculation | `**Given**` line first (numbers from the question + the facts that pick the formula), then `**Step n — {name}**` (a few words on what it computes) → one `$$` formula per step: symbols, then the numbers substituted with the operation kept (`12 - 1`), then the value; every term of a sum written out. Last step states the decision or conclusion |
| Compare / contrast | A table: one column per thing compared, one row per aspect |
| Process / sequence | A `mermaid` flowchart (≤ 8 nodes) + 1–2 bullets. Use `flowchart LR`; with more than 5 steps, group them in `subgraph`s (`direction LR` inside each). No arrow that points back to an earlier node or subgraph: a back edge makes mermaid reorder the whole chart. Say "iterative / feedback" in a bullet instead |
| Define / explain | A short bullet list or a table, not a paragraph |

- **Add a chart when the answer has numbers, a distribution, a proportion or a fitted line** and a picture shows *why* the answer is what it is (e.g. support vs confidence as two bars with the same numerator; a shaded tail area; a regression line through the points). Skip it for pure concept questions.
  - Draw it in code (R or Python with matplotlib; use whatever the vault's own instructions name for each subject), headless, as PNG: light grey background, one accent fill colour, a title that states the insight, labelled axes.
  - Save to a `media/` folder next to the note as `{SUBJECT} Lec NN Self-test Qn.png` (for a lab note: `{SUBJECT} Lab NN Self-test Qn.png`). Image names must be unique in the vault, so check before writing.
  - Embed it inside the callout right after the `**Answer:**` line: `> ![[{SUBJECT} Lec NN Self-test Qn.png]]`.
- **`Source:` is one of three:**
  - `note §{Concept}` — the answer is stated in this note's own concept block.
  - `official lab / tutorial answer` — copied from the lab or tutorial solution.
  - `AI-derived (checked in Python / R)` — you worked it out. For any calculation, run it in code before writing it, and say which language you used.
- **Can't answer from the material?** Write `> Not covered in the note — check the slides.` as the body. Never invent an answer.
- Write the answer in the note's language.

### Footer
```
---
← [[SUBJECT-CODE - MOC]]
Previous: [[SUBJECT-CODE Lec 02 — Topic]]
Next: [[SUBJECT-CODE Lec 04 — Topic]]
```

## Quality bar

- No filler. Every line earns its place.
- Define every acronym on first use — `SDLC (Software Development Life Cycle)`.
- Concrete examples beat abstract description.
- Mark uncertainty with `> [!warning] Vague in lecture — verify with textbook.` Do not invent content.
- Don't paraphrase slide bullets — restructure into the per-concept template. 10 bullets often collapse into 1 table + 1 diagram.
- No essay paragraphs. Notes are for scanning.
- Emoji is functional, not decoration — only as section markers: 🧩 concept · 📇 flashcards · 🎯 cheat sheet · 🧪 self-test · ⚠️ exam-likely · 🔑 key insight.

## Execution order

When given a lecture:

1. Identify subject code + lecture number + topic
2. **Run source coverage reconciliation** (see section above) — extract body banners, diff against outline slide, build the reconciled subtopic list. **Do not skip this step**, even if the outline looks complete.
3. Write YAML frontmatter (verify each key on its own line before continuing)
4. Insert the `<!-- source-coverage: ... -->` comment block immediately after the YAML closing `---`
5. H1 title
6. 5-second TLDR
7. Lecture Map callout
8. Opening `mindmap` — must reflect the reconciled subtopic list, not the outline slide
9. Table of contents — same
10. Per-concept blocks (6-part template each) — one per reconciled subtopic
11. Flashcard bank → cheat sheet → self-test (each question followed by its collapsed `[!check]-` answer, laid out by question type; run any calculation in code first, draw a chart where numbers need one)
12. Footer with MOC + prev/next links

If anything critical is unclear, ask one question first, then proceed.

## Output file

**In an Obsidian vault** (Claude Code working in the vault): save to `{subject_folder}/Lectures/{SUBJECT} Lec NN — {Topic}.md` (zero-padded lecture number, en-dash `—`), creating `Lectures/` if it is missing. The subject folder is the one holding the subject's MOC and `Concepts/`; if the vault's own `CLAUDE.md` or rules name a different place or filename, follow them. If the subject still has lecture notes at the subject-folder root (the older layout), save the new one to `Lectures/` anyway and, in the closing line, offer to move the older ones there with `git mv` (wikilinks keep working: Obsidian resolves them by filename).

**Without a vault** (e.g. claude.ai upload): save to `/mnt/user-data/outputs/` with filename `[SUBJECT-CODE]_Lec_[NN]_[topic-slug].md` (zero-padded lecture number, kebab-case topic), then present it for download.

## Self-check before delivering

Before saving the file, verify:

- [ ] YAML opens and closes with `---` on their own lines
- [ ] Every YAML key is on its own line (no two keys on one line)
- [ ] All YAML lists use block form (`- item` on indented lines)
- [ ] Wikilinks in YAML lists are quoted
- [ ] **Source coverage reconciliation was run** — `<!-- source-coverage: ... -->` block exists right after YAML, and every body banner is either in `reconciled:` or has a justification in `body-only-skipped:`
- [ ] **Every `reconciled:` entry has a matching `### 🧩` block in the body** — count them and confirm equal
- [ ] At least 8 wikilinks in the note body
- [ ] At least one diagram per concept
- [ ] Each diagram was picked from the decision table for its concept (not defaulted — if 3+ same type appear consecutively, each was a deliberate choice)
- [ ] Flashcard count is 10–25
- [ ] Every self-test `**Qn.**` has a `> [!check]-` answer with a `Source:` line
- [ ] Footer includes MOC backlink

If any check fails, fix before delivering.

## Adding answers to an older note

Notes generated before v1.8 have self-test questions without answers. Triggers: "补 self-test 答案 for {SUBJECT}", "add self-test answers to {note}". This is the only part of GENERATE that edits an existing note.

1. **Scope.** One note, or every note of a subject that has a `## 🧪 Self-test` section without `[!check]-` callouts (lecture notes and lab / tutorial notes alike). List them and confirm in one line.
2. **Read** the note, the atomic notes it links in each question's `Tests:` line, and, if one exists, the lab or tutorial note on the same topic (its worked solutions are an `official lab / tutorial answer` source). Do not re-read the source PDF.
3. **Edit only the `## 🧪 Self-test` section** (plus any chart PNGs it embeds, in the note's `media/` folder). Keep every question's wording as it is. Add one answer callout after each question, following the rules in § Self-test above, layout by question type and charts included. If the section is a `1.` list, convert each item to a `**Qn.**` paragraph with its `Tests:` line below it; the question text stays word for word.
4. **Leave everything else alone**: the YAML, the `source-coverage` block, concept blocks, flashcards and the footer.
5. **Preview the first note** as a diff and wait for a yes. After that, for a whole subject, write the rest and report per note: questions answered, how many are `AI-derived`, how many are "not covered".

## After delivering: offer atomic concept notes (ask-on-demand)

Once the lecture note is saved and shown, **before ending your turn**, offer the user atomic concept note extraction.

Show a compact menu listing the major `[[Concept Name]]` wikilinks from the note (the ones that got their own 6-block, not minor glossary terms). Format:

```
✅ Saved: OOAD Lec 03 — Class Diagram.md

Want atomic concept notes extracted for cross-lecture linking and Canvas use?
The lecture note already has the full detail — atomic notes are short standalone pages so each concept becomes its own Graph View node.

Concepts in this lecture:
  1. [[Class Diagram]]
  2. [[Association]]
  3. [[Multiplicity]]
  4. [[Inheritance]]
  5. [[Encapsulation]]

→ Reply with numbers (e.g. "1, 3, 4") to extract those
→ Reply "all" to extract all
→ Reply "no" or just continue with something else to skip
```

**If user picks some/all**: for each chosen concept, create a short atomic note in `{subject_folder}/Concepts/`, one level above `Lectures/` (outside a vault: alongside the lecture note). Each atomic note contains:

- YAML with `type: concept`, `subject:`, `level:` (1/2/3 — your estimate based on how foundational it is), `parent:`, `tags:`. When the concept's heading in the lecture note is tagged `#exam-likely`, add `exam-likely` to `tags:` (CANVAS reads it for the ⭐); otherwise leave it out.
- 2-3 sentence definition (the plain-English intro from the lecture note's 6-block, block 1)
- The diagram for this concept (copied from the lecture note, block 2)
- A `## Key points` section — bulleted compression of blocks 3–5 (table + memory hook + exam bullets)
- A `## Worked example` section — copy block 6 from the lecture verbatim (full traced example, trace table, real-number computation, or case-study walkthrough). If the lecture's 6-block lacks block 6, write `_(no worked example in source lecture)_` and don't fabricate.
- A `## Mentioned in` section listing wikilinks back to lecture notes that reference this concept (currently just this lecture; user / future runs will add more)
- A `## Related concepts` section with sibling wikilinks

The worked example is what makes atomic notes useful for cross-lecture revision: the user can open `[[K-Means]]` later and see both *what it is* and *how it actually runs* without bouncing back to the source lecture.

**`parent:` rules** — critical for cross-linking to work in Obsidian:

- Set `parent:` to a wikilink whose target is the **exact filename of the just-saved lecture note** (without the `.md` extension).
- Example: if the lecture note was saved as `DSF Lec 04 — Exploratory Data Analysis (new).md`, then atomic notes must use:
  `parent: "[[DSF Lec 04 — Exploratory Data Analysis (new)]]"`
- Do **NOT** invent a "cleaner" wikilink name (e.g. dropping the `(new)` suffix or matching an older filename). The parent wikilink must resolve to a file that actually exists in the vault — typically the file you just wrote.
- The `## Mentioned in` section follows the same rule: wikilinks point to the exact filename of the source lecture, not a guess.

Filename: `[Concept Name].md` (Title Case, as it appears in wikilinks).

**Do NOT auto-extract** without the user picking. Stub concept files pollute the vault.

**Do NOT redirect users to a separate `lecture-atomic` skill** — atomic note extraction lives inside the GENERATE mode.

## After atomic extraction: offer MOC auto-update (preview-then-write)

Once both the lecture note and any chosen atomic notes are saved, **before ending your turn**, offer to insert the new lecture into its subject MOC. This kills the most common LINT C4 finding ("lecture missing from MOC") and saves the user a manual edit each time.

### Step 1 — Locate the MOC

Search the vault for `{SUBJECT} - MOC.md` (regular hyphen, single spaces, e.g. `DSF - MOC.md`). Typical locations:

1. `{Subject} Note/{SUBJECT} - MOC.md` (most common — matches the per-subject folder convention)
2. Vault root
3. Any sibling folder containing other notes for that subject

If **no MOC exists**, skip this whole step. Tell the user: *"No `{SUBJECT} - MOC.md` found in the vault — skipping MOC update. Create one with the MOC template when you're ready."* Then end.

If **multiple MOCs match** (e.g. one in `Test/` and one in `DSF Note/`), pick the one in the same folder family as where the lecture was saved. Don't update both.

### Step 2 — Check if already present

Read the MOC. If the lecture's wikilink (exact filename without `.md`, including any `(new)` suffix) already appears anywhere in the MOC, skip insertion — just report *"Already in `{SUBJECT} - MOC.md`, no update needed."* and end.

If the MOC lists lectures with a Dataview query on `subject` and `type = "lecture-notes"` (the shipped `templates/subject-MOC-template.md` does), the new lecture shows up by itself: report *"`{SUBJECT} - MOC.md` lists lectures automatically, no update needed."* and end.

### Step 3 — Plan the insertion

Find the lecture-list section in the MOC. Look for headings in this order:

1. `## Lecture Order`
2. `## Lectures`
3. `## Lecture List`
4. `## Order`
5. Any `##` heading whose body is a list of `[[{SUBJECT} Lec NN — …]]` wikilinks

If none of these exist, **fall back** to appending a new `## Lecture Order` section at the end of the MOC (above any `---` footer if present).

Within the found list, **insert in lecture-number order**. Parse existing entries' lecture numbers from the wikilink text (`[[DSF Lec 04 — …]]` → `04`). Place the new entry so the list stays sorted ascending. If the existing list isn't sorted (the user has manually re-ordered), insert *after* the entry with the highest number lower than the new one — don't re-sort the whole list.

Match the formatting of existing entries exactly:

- If existing rows are `- [[DSF Lec 04 — Topic]] — \`Lec04.pdf\`` → use the same source-filename suffix
- If existing rows are just `- [[DSF Lec 04 — Topic]]` → use that bare form
- Same indentation, same bullet character, same trailing whitespace

If the MOC is freshly created with no entries yet, use the bare form: `- [[{SUBJECT} Lec NN — Topic]]`.

### Step 4 — Show diff preview, then ask

Present the planned change as a unified-diff-style preview in chat, **before** writing:

```
Proposed change to `DSF Note/DSF - MOC.md`:

  ## Lecture Order
  - [[DSF Lec 03 — Data Preprocessing]] — `Lec03 Data Preprocessing.pdf`
+ - [[DSF Lec 04 — Exploratory Data Analysis (new)]] — `Lec04 EDA.pdf`
  - [[DSF Lec 05 — Data Mining]] — `Lec05 Data Mining.pdf`

Insert this line? (yes / no / edit)
```

- `yes` → write the edit using the Edit tool. Confirm: *"✅ Updated `DSF - MOC.md`."*
- `no` → skip. Don't argue, don't re-prompt.
- `edit` → ask the user what to change (wikilink form, source filename, placement), then re-show the diff. Loop until `yes` or `no`.

### Constraints — do not violate

- **Single insertion only.** Edit one line in one MOC. Don't reorder existing entries, don't reformat other sections, don't touch the MOC's "Core Threads" or any custom user-curated section.
- **Never overwrite the MOC**. Use Edit (target the precise insertion point with sufficient surrounding context), not Write.
- **If the MOC has a complex layout** (nested callouts, Dataview blocks that don't list the lectures, mixed lecture+concept lists in the same section) and you cannot confidently identify the safe insertion point, skip auto-update and tell the user: *"MOC has a custom layout — auto-insertion isn't safe. Add `[[{filename}]]` manually under the lecture list."* Don't guess.
- **Don't update any other MOC** (e.g. a cross-subject `Index - MOC.md` or a yearly `2026 - MOC.md`). Only touch `{SUBJECT} - MOC.md`.
- **No backwards-compat shims.** If the just-saved lecture has a `(new)` suffix because Test sandbox is in use, the wikilink should include the suffix exactly. Don't generate two entries (one with and one without) — the user migrates `(new)` manually later.

### Why this is opt-in per-run, not silent

MOCs accumulate user-curated content over time (intros, study commentary, custom section ordering). A bug in auto-insertion that touches the wrong line can stomp meaningful prose. The diff preview is non-negotiable: cheap on tokens, expensive to skip.
