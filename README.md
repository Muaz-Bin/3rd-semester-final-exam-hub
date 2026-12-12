# 3rd Semester Final Exam Hub

A one-page study site for final exams: notes, 1-minute summaries (English and বাংলা), worked examples, YouTube videos in a pop-up, mock tests with model answers, and real class-test questions with answers. Works on phones.

**Open it:** visit the GitHub Pages link, or on your own PC double-click `Start-Hub.bat` (needs Python). Opening `index.html` straight from disk works too, but YouTube won't play videos inside it.

## Add a new subject

1. Copy `subjects/_template` to `subjects/<id>` (for example `subjects/math`).
2. In `subject.json`, set `id` to the same name as the folder, then fill in the name, exam date, colour and teacher's list (`plan`).
3. Fill in the files:

| File | What goes in it |
|---|---|
| `outline.md` | Notes. `# BLOCK n (Day, date): TITLE` then `## 1.1 Topic` sections |
| `tests.md` | `## MOCK TEST — SET A (focus)` then `**Q1.** …` questions |
| `answers.md` | `## A1` … a model answer for every question (Set A, Q1) |
| `examples.md` | `## 1.1` … a worked example for each topic |
| `summaries.md` | `## 1.1` with `### EN` and `### BN` bullet lists |
| `classtests.md` | `## Class Test 01 \| Q1 \| 3`, question, `???`, answer |
| `videos.json` | `[["youtubeId", "title", "12:34"], …]` |
| `bn/outline*.md`, `bn/examples.md` | Optional Bangla lessons. Same `## ` headings and code blocks as the English files; only the prose is translated |

4. Run `python build.py`. This rebuilds `index.html` with every subject.
5. Commit and push. GitHub Pages updates in about a minute.

**Voice:** every topic has a 🔊 Listen button that reads the summary, notes and example aloud (English or Bangla voice, depending on the language switch). It uses the browser's built-in speech, which works best in Chrome on Android and in Microsoft Edge on PC.

Markdown supported: headings, **bold**, *italic*, lists, tables, `> quotes`, `- [ ]` checkboxes, and fenced code blocks (``` … ```) for tree and graph diagrams. `[3]` becomes a "3 marks" badge.

**Maths:** write powers as `2^i`, `2^(h+1)` or `n²`, and log bases as `log2 n`, `log_k n` or `log₂ n`. The page shows them in textbook form: 2<sup>i</sup>, 2<sup>h+1</sup>, log<sub>2</sub> n. Code blocks are left as they are.
