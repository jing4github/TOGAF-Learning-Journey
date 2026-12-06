# CLAUDE.md — TOGAF Learning Journey

This repo tracks Jing's preparation for the TOGAF certification. Jing is an ESL learner living in Canada and
cannot rely on the 30-minute extra exam time for non-native speakers, so **reading speed and vocabulary are a priority**.

## How to communicate with Jing
- Jing may ask questions in Chinese or English. **Always reply in English**, even to Chinese questions.
  Use Chinese only when Jing explicitly asks for a Chinese explanation.
- **All files in this repository must be written in English**, even when the request was in Chinese
  (glossary, journal, summaries, quizzes, plans). Translate Jing's Chinese input into English before saving it.
- Use clear, simple English. Short sentences. Avoid idioms unless explaining them.
- When you use a TOGAF term for the first time in a reply, give a short plain-English meaning in brackets.

## Routing rules
- **Any request to explain a word or phrase** ("what does X mean?", "explain X", "I don't understand X",
  "what is the difference between X and Y?") → delegate to the `vocabulary-coach` agent. It explains the term
  AND records it in `02-vocabulary/glossary.md`. Show Jing the explanation it returns.
- Notes from study sessions → `03-journal/YYYY-MM-DD.md` using `templates/journal-entry.md`.
- Topic summaries → `01-materials/summaries/` using `templates/topic-summary.md`.
- Quizzes → `04-assessments/quizzes/`; scores and weak areas → `04-assessments/results/`.

## Conventions
- File names: lowercase-with-hyphens. Dates: ISO `YYYY-MM-DD`.
- Do not invent exam facts (fees, number of questions, pass marks). Mark unknowns as `TODO: verify` and
  check against The Open Group's official site.
- Base TOGAF content on the TOGAF Standard, 10th Edition unless Jing says otherwise.
- The official standard (Fundamental Content, C220 Parts 0–5 PDFs) is stored locally in
  `togaf-standard-10th-edition-fc-evaluation-bundle-2025-05_1/`. Use it to verify exact definitions and wording.
  It is under a personal-use license: it is git-ignored and must **never** be committed, copied into tracked
  files in bulk, or published. Short quotes for study notes are fine.
- Primary learning material: a Udemy course. Its downloaded materials (Foundation course PDF) are in
  `udemy-course-materials/` — copyrighted, git-ignored, never commit or publish. Use it to follow the course's
  topic order and terminology. Jing's own lecture notes go in `01-materials/sources/`.
