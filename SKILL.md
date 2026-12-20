---
name: lecture-notes
description: Generate Obsidian-ready revision notes from any university lecture material (PDFs, PPTs, slide decks, screenshots, or pasted lecture text) — and manage the resulting note system. Use this skill whenever the user uploads lecture content, course slides, or class materials, mentions taking notes, processing a chapter or lecture, converting lecture material, or building revision notes for any course or subject. ALSO use this skill when the user asks to lint / health-check / audit / fix existing notes, generate an Obsidian Canvas / visual map / knowledge graph / exam map for a subject, create an exam revision pack / summary spanning multiple lectures, build an exam drill pack from past-year papers, quizzes, tutorials or labs (question-type frequency, solving SOPs, worked solutions with sources), build exam answer books (concept and calculation, 答题本) from a drill pack, build an Obsidian Bases tracker / database view / dashboard for a subject, backfill atomic concept notes from existing lectures, or check where a subject's notes stand and which mode to run next. Works subject-agnostically across CS, sciences, humanities, medicine, law, and any other discipline.
---

# Lecture Notes Skill — Router

This skill has multiple modes. Detect which mode the user wants from their input, then read the corresponding mode file and follow its instructions in full.

## Mode detection

Match the user's request against these triggers, in order:

| Trigger | Mode | File to read |
|---|---|---|
| User uploaded lecture file(s) (PDF/PPT/PPTX/PNG/screenshots), OR mentioned a new lecture / chapter / class to process, OR pasted lecture text, OR "补 self-test 答案", "add self-test answers" (older notes without answers) | **GENERATE** | `modes/generate.md` |
| "lint", "check", "audit", "health check", "validate", "rate", "find issues in my [subject] notes", "fix my notes", "检查", "审一下", "体检", "评分" | **LINT** | `modes/lint.md` |
| "canvas", "visual map", "knowledge graph", "concept map", "exam map", "exam canvas", "revision map", "画图", "知识图谱", "考前 canvas", "考试地图", "make a canvas / mindmap for [subject]" (no lecture file uploaded) | **CANVAS** | `modes/canvas.md` |
| "exam pack", "revision pack", "summarize Lec X to Y", "exam revision for [subject]", "consolidate lectures N-M", "复习包", "复习总结", "考前总结", "study path", "学习路径", "下一步学什么" | **REVISION** | `modes/revision.md` |
| "drill pack", "drill [subject]", "past year", "刷题本", "考题分析", "考前刷题" | **DRILL** | `modes/drill.md` |
| "answer book", "[subject] 答题本", "答题本", "concept 本", "计算本", "考场写法" | **ANSWER** | `modes/answer.md` |
| "tracker", "revision tracker", "make a tracker", "build a tracker for [subject]", "database view for [subject]", "dashboard for [subject]", "进度表", "复习追踪", "追踪表" | **TRACKER** | `modes/tracker.md` |
| "status", "DM 状态", "DM 现在该做什么", "我该用哪个 mode", "这个 skill 怎么用", "help", "所有科目状态" | **STATUS** | `modes/status.md` |
| "extract atomic", "backfill atomic notes", "extract concepts for [subject]", "generate atomic notes for [lecture]", "atomic notes for past lectures", "补 atomic", "回填概念" | **EXTRACT-ATOMIC** | `modes/extract-atomic.md` |

## Routing rules

- **One mode per invocation.** Don't try to combine modes in a single turn unless the user explicitly chains them ("generate this lecture **and then** lint it").
- **Read the mode file before acting.** Do not generate notes / canvas / revision packs / trackers / atomic notes from memory of what this router says — the rules live in the mode files.
- **If ambiguous**, ask the user once which mode they want. Don't guess.
- **If the user uploaded a lecture but also said "lint"**, ask which they meant — they're orthogonal operations.
- **GENERATE is the default** if a lecture file is present and no other mode keyword appears.
- **REVISION vs DRILL:** "what's in the lectures" (summary, formulas, study path) → REVISION; "what will the exam ask / how do I solve it" (past year, tutorial questions, worked solutions) → DRILL.
- **DRILL vs ANSWER:** how to solve it → DRILL; what to write / memorise in the exam (答题本) → ANSWER. ANSWER needs a Drill Pack first.
- **"下一步学什么" (which concepts) → REVISION; "该做什么" / "状态" (which note work) → STATUS.**
- **CANVAS builds one subject Mind Map** (text cards only; "exam map" / "knowledge map" requests also land here) — see `modes/canvas.md` for trigger disambiguation.

## After dispatching

Once you've read the mode file, follow it as if it were the entire skill. The router's job ends after the dispatch — do not re-consult this file mid-execution.
