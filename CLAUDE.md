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

## Routing rules (agents in `.claude/agents/`)
| Jing says… | Agent |
|---|---|
| "What does X mean?", "explain X", "X vs Y?", "I don't understand X" | `vocabulary-coach` — explains AND records in `02-vocabulary/glossary.md` |
| Pastes a passage: "find the hard words", "help me read this" | `vocabulary-coach` — lists TOGAF terms, formal document English, and exam signal words; records them |
| "Is this right?", "what does the standard say?", disputes an answer, brings outside analysis | `standard-checker` — exact quote + section + verdict |
| "Quiz me", "5 questions on…", "mock exam", "drill…", submits answers | `quiz-master` — creates / grades quizzes, updates `04-assessments/weak-areas.md` |
| "What should I study today?", progress, missed days, weekly review, plan change | `study-planner` — maintains `00-plan/` |
| "Today I studied…", "summarize Section N / this week" | `summarizer` — journal entries and topic summaries |

- Show Jing what the agent returns (in simple English). Agents cannot talk to Jing directly.
- Chain agents when useful: new words found by `quiz-master` or `summarizer` → `vocabulary-coach`.
- "Quiz me on my words" (glossary review) → `vocabulary-coach`, not `quiz-master`.

### Running a quiz (main conversation)
1. Ask `quiz-master` to create it. Show Jing all questions and the time limit.
2. Record the start time with `date` when Jing is ready; record the end time when Jing submits answers.
3. Send the quiz file name, Jing's answers, and both times to `quiz-master` for grading. Never reveal answers before grading.

## Reference sources
- Searchable text of the licensed PDFs (created by `tools/extract-all.sh`, git-ignored, re-run after adding PDFs):
  - Standard: `togaf-standard-10th-edition-fc-evaluation-bundle-2025-05_1/text/C220-Part{0..5}e.txt`
    (0 Core Concepts + Definitions · 1 ADM · 2 ADM Techniques · 3 Applying the ADM · 4 Architecture Content · 5 EA Capability & Governance)
  - Course: `udemy-course-materials/text/` (section → page map: `00-plan/course-outline.md`)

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
