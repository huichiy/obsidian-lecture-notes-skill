# Examples

Sample outputs from the lecture-notes skill, used to illustrate what each mode produces. They are based on my own course notes.

## Files

| File | Mode | What it is |
|---|---|---|
| `sample-lecture-note.md` | GENERATE | A real lecture note for "Exploratory Data Analysis" — shows the full 6-block per-concept template, YAML schema, 13 Mermaid diagrams, 25 flashcards, cheat sheet, self-test. |
| `sample-atomic-concept.md` | GENERATE atomic-extraction step | A `type: concept` atomic note for "Box Plot" — short definition, single diagram, `parent:` pointing back to the lecture, `Mentioned in` + `Related concepts` backlinks. |
| `sample-canvas.canvas` | CANVAS (Mind Map) | A small Mind Map: root → topic → lecture → concept text cards with short descriptions, and the Confident / Weak / Notes zones. Real output has the same shape, just more branches. |
| `vault-CLAUDE.md` | — | A sample `CLAUDE.md` for the vault itself (not the skill): subjects, naming, folders to leave alone. |
| `workflow-en.html` / `workflow-en.png` | — | Source and render of the README's workflow diagram (English). |
| `workflow-zh.html` / `workflow-zh.png` | — | The same diagram in Chinese. Change both when a mode or trigger phrase changes. |
| `archive/` | — | The workflow image used up to v1.12.4, replaced 2026-12-23. |

## What's NOT in here

- Tracker (`.base`) — see `templates/subject-tracker-template.base` in the repo root.
- MOC template — see `templates/subject-MOC-template.md`.
- CSS snippet — see `styles/concept-levels.css`.

## Notes

- The sample canvas's wikilinks point to notes that aren't in this folder, so they show as unresolved here. Real Mind Maps use the same `text` nodes — never `file` embeds.
- The sample lecture note was generated before v1.3, so it has no `source-coverage` record, and the sample atomic note has no `## Worked example` section. Current output has both.
- The sample lecture note references prev/next lectures (`DSF Lec 03` / `DSF Lec 05`) that don't exist in this examples folder — that's intentional, showing the link format. In a real vault these would resolve.
