# Vocabulary

Maintained by the `vocabulary-coach` agent (`.claude/agents/vocabulary-coach.md`).

- `glossary.md` — master list, alphabetical, one entry per term.

## Categories
| Tag | Meaning |
|---|---|
| `togaf-term` | Official TOGAF concept (e.g. Architecture Building Block) |
| `ea-general` | General enterprise architecture / IT / business term |
| `formal-english` | Formal / professional document word, not TOGAF-specific, where a short dictionary translation misleads (e.g. *pertain*, *constitute*, *stipulate*). Entries add a translation trap, register, common patterns, and a model sentence for your own writing |
| `exam-english` | Ordinary English word that appears in exam questions and slows reading (e.g. *mandate*, *concurrently*) |
| `phrase` | Multi-word expression or idiom |

## Mastery levels
`new` → `learning` → `known`.
- Any answered word that is not yet known becomes `learning`.
- **2 correct answers in a row → `known`.** A wrong answer resets the count to 0.
- Known words leave the practice deck.

The counts are kept in `flashcard-progress.json`. Both the flashcard app and the vocabulary coach use this rule.

## Flashcards
Double-click `tools/flashcards/start-flashcards.bat`, or run `python tools/flashcards/flashcards.py`.
A browser page opens (on this computer only, `http://127.0.0.1:8765`).
- Each card shows a random word that is not `known`, with 4 possible meanings. Keys **1–4** choose.
- The back of the card shows the meaning, examples, and translation trap. Click **More** for the other fields.
- Your result is saved to `glossary.md` right away.
- Close the window, or press Ctrl+C, to stop.

You can also ask Claude "quiz me on my new words".
