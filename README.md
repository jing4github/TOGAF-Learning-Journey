# TOGAF Learning Journey

Jing's personal workspace for preparing for the TOGAF certification exams, with Claude Code as study partner.

## Folder map

| Folder | Purpose |
|---|---|
| `00-plan/` | Study plan, weekly schedule, exam facts and target dates |
| `01-materials/` | `sources/` = original notes and links; `summaries/` = Claude's summaries per topic |
| `02-vocabulary/` | **TOGAF + exam-English glossary** (maintained by the `vocabulary-coach` agent) |
| `03-journal/` | Daily study journal, one file per day (`YYYY-MM-DD.md`) |
| `04-assessments/` | `quizzes/` (+ `answer-keys/`), `results/`, `weak-areas.md` tracker |
| `05-practice/` | Scenario exercises and practice designs |
| `templates/` | Templates for journal entries, summaries, quizzes |
| `.claude/agents/` | Specialist agents (see below) |
| `tools/` | Helper scripts |

## Agents

| Agent | Job |
|---|---|
| `vocabulary-coach` | Explains words and phrases in plain English and records them in `02-vocabulary/glossary.md` |
| `standard-checker` | Checks answers and claims against the official TOGAF Standard text; returns quote + section + verdict |
| `quiz-master` | Creates exam-style quizzes and mock exams, grades them, tracks weak areas and timing |
| `study-planner` | Daily "what to study", progress tracking, re-planning when behind |
| `summarizer` | Journal entries and topic / weekly summaries |

Planned later: `practice-designer` (scenario practice for the Practitioner exam).

## Tools
- `tools/extract-all.sh` — converts the local (git-ignored) PDFs to searchable text for the agents. macOS only, no installs.
