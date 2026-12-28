#!/usr/bin/env python3
"""
check.py - five checks before a text goes out.

  python3 check.py draft.txt --kind caption
  python3 check.py draft.txt --kind caption --voice ~/.claude/instagram/voice.md

Exit code 0 when all five are OK, 1 otherwise. Nothing is uploaded. It is a style
check, not an AI detector.
"""
import argparse
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "humanizer"))
import humanize as hz  # noqa: E402


def limits():
    with open(os.path.join(HERE, "limits.json"), encoding="utf-8") as fh:
        return json.load(fh)


def never_say(path):
    """the words after 'I never say:' in voice.md, or None when there is no file"""
    if not path or not os.path.exists(os.path.expanduser(path)):
        return None
    with open(os.path.expanduser(path), encoding="utf-8") as fh:
        found = re.search(r"(?im)^[\s*-]*I never say\W*:?\s*(.+)$", fh.read())
    return [w.strip(" .*\"'") for w in found[1].split(",") if w.strip(" .*\"'")] if found else []


def has(word, text):
    return re.search(r"(?<!\w)" + re.escape(word) + r"(?!\w)", text, re.IGNORECASE)


def run(text, kind, voice=None):
    lex = hz.load_lexicon()
    lang = hz.detect_lang(text)
    rules = hz.rules_for(lex, lang)
    plain, _ = hz.protect(hz.straight(text))
    rows = []
    n = text.count("\u2014") + len(re.findall(r"(?<=\w) ?--+ ?(?=\w)", text))
    rows.append(("Dashes", n == 0, "none" if n == 0 else f"{n} to remove"))
    stock = [t for t in [e["find"] for e in rules["replace"]] + rules["drop"] + rules["flag"]
             if re.search(r"\b" + hz._pattern(t) + r"\b", plain, re.IGNORECASE)]
    rows.append(("Stock words", not stock, "none" if not stock else ", ".join(stock[:6])))
    table = hz._invisible_table(lex)
    hidden = sum(1 for i, c in enumerate(text) if ord(c) in table and not hz.keep_invisible(text, i))
    rows.append(("Hidden characters", hidden == 0, "none" if hidden == 0 else f"{hidden} to remove"))
    size, top = len(text.strip()), limits()[kind]
    rows.append(("Length", size <= top, f"{size} of {top}"))
    words = never_say(voice)
    mine = [w for w in words or [] if has(w, text)]
    staged = [s["name"] if "name" in s else "staged phrase" for s in hz.scan_structures(text, lex, rules)]
    detail = ", ".join(mine + staged) or ("none of your never-words" if words else "no voice.md, staged phrases only")
    rows.append(("Your style", not (mine or staged), detail))
    return rows


def main():
    ap = argparse.ArgumentParser(description="Five checks before a text goes out.")
    ap.add_argument("file", nargs="?", default="-", help="a text file, or - for stdin")
    ap.add_argument("--kind", choices=list(limits()), default=list(limits())[0])
    ap.add_argument("--voice", help="your voice.md")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    if args.file == "-":
        text = sys.stdin.read()
    else:
        with open(args.file, encoding="utf-8") as fh:
            text = fh.read()
    rows = run(text, args.kind, args.voice)
    good = all(ok for _, ok, _ in rows)
    if args.json:
        print(json.dumps({"ready": good, "checks": [{"check": n, "ok": ok, "detail": d} for n, ok, d in rows]}, indent=2))
    else:
        for name, ok, detail in rows:
            print(f"  {'OK ' if ok else 'FIX'}  {name:<18} {detail}")
        print("\n  " + ("Ready for your yes." if good else "Not ready."))
    sys.exit(0 if good else 1)


if __name__ == "__main__":
    main()
