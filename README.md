# ExamMark AI (IGCSE CAIE / Edexcel-ready)

ExamMark AI is a starter app for building an exam-practice and marking platform that can:

1. Ingest official syllabus and marking-scheme data.
2. Grade student answers using configurable marking rules.
3. Ask authentic past-paper questions from your licensed dataset.
4. Generate paper-style questions using your stored paper templates.

> **Important legal note:** This repo does **not** ship copyrighted past papers or marking schemes. You must load content you are licensed to use.

## Features

- **Board-aware data model** (`CAIE` and `EDEXCEL` built in).
- **Subject-level syllabus storage** (topic objectives + command words).
- **Markscheme-driven grading** with deterministic breakdown.
- **Question serving** from stored past-paper question bank.
- **Paper-style question generation** from your own templates and topic tags.
- **Zero external dependencies** for core logic (simple local JSON storage).

## Quick start

```bash
python -m app.main health
```

## CLI commands

- `python -m app.main health`
- `python -m app.main grade --question-id ... --answer ...`
- `python -m app.main ask --board CAIE --subject Mathematics --topic algebra`
- `python -m app.main generate --board EDEXCEL --subject Biology --topic enzymes --marks 6`

## Data model philosophy

To reach exact board behavior, ingest official material into:

- `SyllabusRecord`: board, subject, code, session year, objectives, command words.
- `QuestionRecord`: board, subject, paper id, question text, marks, topic tags.
- `MarkschemeRecord`: question id, total marks, point-by-point rubric, accepted alternatives.

Current storage uses `data/*.json` so you can prototype quickly before moving to PostgreSQL.
