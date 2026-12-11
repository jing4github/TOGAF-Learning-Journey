#!/usr/bin/env python3
"""Local flashcards for 02-vocabulary/glossary.md.

Run:  python tools/flashcards/flashcards.py      (or double-click start-flashcards.bat)
Then answer the cards in the browser page that opens. Press Ctrl+C in the terminal to stop.

- Shows only terms whose Mastery is not "known".
- Mastery rule: 2 correct answers in a row -> "known"; any answered card that is not known -> "learning";
  a wrong answer resets the count to 0.
- Writes the new Mastery back into glossary.md and keeps the answer counts in flashcard-progress.json.
Only the Python standard library is used. The server listens on 127.0.0.1 (this computer only).
"""
import argparse
import datetime
import json
import re
import sys
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
PAGE = HERE / "index.html"
KNOWN_STREAK = 2  # correct answers in a row needed for "known"

FIELD_RE = re.compile(r"^- \*\*(.+?):\*\*\s?(.*)$")
MASTERY_RE = re.compile(r"(\*\*Mastery:\*\*\s*)([\w-]+)")


def read_raw(path: Path) -> str:
    with open(path, encoding="utf-8", newline="") as f:  # keep CRLF / LF exactly as they are
        return f.read()


def write_raw(path: Path, text: str) -> None:
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def parse_glossary(text: str) -> list:
    cards, cur = [], None
    for line in text.splitlines():
        if line.startswith("### "):
            cur = {"term": line[4:].strip(), "mastery": "new", "fields": {}}
            cards.append(cur)
        elif line.startswith("## "):
            cur = None
        elif cur is not None:
            m = FIELD_RE.match(line)
            if not m:
                continue
            key, val = m.group(1).strip(), m.group(2).strip()
            if key == "Added":  # "- **Added:** 2026-12-11 · **Mastery:** new"
                mm = MASTERY_RE.search(line)
                if mm:
                    cur["mastery"] = mm.group(2)
                val = val.split("·")[0].strip()
            cur["fields"][key] = val
    return cards


def set_mastery(glossary: Path, term: str, level: str) -> bool:
    lines = read_raw(glossary).splitlines(keepends=True)
    inside = False
    for i, line in enumerate(lines):
        s = line.rstrip("\r\n")
        if s.startswith("### "):
            inside = s[4:].strip() == term
            continue
        if inside and s.startswith("## "):
            break
        if inside and "**Mastery:**" in s:
            lines[i] = MASTERY_RE.sub(lambda m: m.group(1) + level, line, count=1)
            write_raw(glossary, "".join(lines))
            return True
    return False


class App:
    def __init__(self, glossary: Path, progress: Path):
        self.glossary, self.progress = glossary, progress

    def load_progress(self) -> dict:
        if self.progress.exists():
            return json.loads(self.progress.read_text(encoding="utf-8") or "{}")
        return {}

    def save_progress(self, data: dict) -> None:
        self.progress.write_text(json.dumps(data, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
                                 encoding="utf-8")

    def cards(self) -> list:
        cards = parse_glossary(read_raw(self.glossary))
        prog = self.load_progress()
        for c in cards:
            c["streak"] = prog.get(c["term"], {}).get("streak", 0)
        return cards

    def answer(self, term: str, correct: bool):
        card = next((c for c in self.cards() if c["term"] == term), None)
        if card is None:
            return None
        prog = self.load_progress()
        p = prog.setdefault(term, {"attempts": 0, "correct": 0, "streak": 0})
        p["attempts"] += 1
        p["last"] = datetime.date.today().isoformat()
        if correct:
            p["correct"] += 1
            p["streak"] += 1
        else:
            p["streak"] = 0
        level = "known" if p["streak"] >= KNOWN_STREAK else "learning"
        if level != card["mastery"]:
            set_mastery(self.glossary, term, level)
        self.save_progress(prog)
        return {"term": term, "correct": correct, "streak": p["streak"], "needed": KNOWN_STREAK,
                "mastery": level, "previous": card["mastery"]}


def make_handler(app: App):
    class Handler(BaseHTTPRequestHandler):
        def send(self, code, body: bytes, ctype="application/json; charset=utf-8"):
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def send_json(self, obj, code=200):
            self.send(code, json.dumps(obj, ensure_ascii=False).encode("utf-8"))

        def do_GET(self):
            if self.path in ("/", "/index.html"):
                self.send(200, PAGE.read_bytes(), "text/html; charset=utf-8")
            elif self.path == "/api/cards":
                self.send_json({"cards": app.cards(), "needed": KNOWN_STREAK})
            else:
                self.send_json({"error": "not found"}, 404)

        def do_POST(self):
            # Requiring JSON blocks simple cross-site form posts to this local server.
            if self.path != "/api/answer" or "application/json" not in self.headers.get("Content-Type", ""):
                return self.send_json({"error": "bad request"}, 400)
            try:
                data = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
                result = app.answer(str(data.get("term", "")), bool(data.get("correct")))
            except (ValueError, OSError) as e:
                return self.send_json({"error": str(e)}, 500)
            if result is None:
                return self.send_json({"error": "unknown term"}, 404)
            self.send_json(result)

        def log_message(self, *args):
            pass

    return Handler


def main():
    ap = argparse.ArgumentParser(description="Glossary flashcards")
    ap.add_argument("--glossary", type=Path, default=ROOT / "02-vocabulary" / "glossary.md")
    ap.add_argument("--progress", type=Path, default=ROOT / "02-vocabulary" / "flashcard-progress.json")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--no-browser", action="store_true")
    args = ap.parse_args()

    if not args.glossary.exists():
        sys.exit(f"Glossary not found: {args.glossary}")
    app = App(args.glossary, args.progress)
    server = None
    for port in range(args.port, args.port + 10):
        try:
            server = ThreadingHTTPServer(("127.0.0.1", port), make_handler(app))
            break
        except OSError:
            continue
    if server is None:
        sys.exit("No free port found.")
    url = f"http://127.0.0.1:{server.server_address[1]}/"
    print(f"Flashcards running at {url}  (Ctrl+C to stop)")
    if not args.no_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
