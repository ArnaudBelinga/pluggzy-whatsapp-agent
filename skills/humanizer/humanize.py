#!/usr/bin/env python3
"""
humanize.py - clean the machine habits out of a draft, in English or French.

  1. INVISIBLE    delete zero-width and format characters nobody types.
                  Joiners inside emoji, flags and non-Latin scripts are kept.
  2. TYPOGRAPHY   em dash -> comma, curly quotes -> straight, ellipsis -> dots.
                  Line breaks, bullets, arrows and French spacing are kept.
  3. LEXICON      swap stock words, only where the sentence stays correct.
                  Links, e-mails, #hashtags, @mentions and {{placeholders}}
                  are never touched.

Words and sentence shapes that need judgement are FLAGGED, not rewritten.
Runs on your machine. Nothing is uploaded.

  python3 humanize.py draft.txt --report
  pbpaste | python3 humanize.py - --report
  python3 humanize.py draft.txt -o clean.txt
  python3 humanize.py draft.txt --lang fr --json
"""
import argparse
import json
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
LEX = os.path.join(HERE, "slop.json")

PROTECT_RE = re.compile(
    r"\{\{.*?\}\}|https?://\S+|www\.\S+|[\w.+-]+@[\w-]+\.[\w.]+|[#@]\w[\w-]*")
SENT_SPLIT = re.compile(r"(?<=[.!?])\s+|\n+")
FR_HINTS = set("le la les des un une est et je tu il elle nous vous on que qui dans pour "
               "pas sur avec ce cette mais plus mon ma mes ton ta tes sont suis ai du au".split())
EN_HINTS = set("the a an is are and i you he she we they that which in for not on with this "
               "but more my your was were have has of to it at be from".split())


def load_lexicon(path=LEX):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def detect_lang(text):
    """'en', 'fr', or 'other' when neither is clear."""
    toks = re.findall(r"[^\W\d_]+", text.lower())
    en = sum(t in EN_HINTS for t in toks)
    fr = sum(t in FR_HINTS for t in toks)
    fr += len(re.findall(r"\b(?:[cjdlnmts]|qu)['’](?=\w)", text.lower()))
    if max(en, fr) < max(1, len(toks) * 0.08):
        return "other"
    return "fr" if fr > en else "en"


def rules_for(lex, lang):
    empty = {"replace": [], "drop": [], "flag": [], "structures": []}
    return lex.get(lang, empty) if lang != "other" else empty


def _emoji_or_script(ch):
    """A character that can legitimately sit next to a joiner."""
    cp = ord(ch) if ch else 0
    return cp >= 0x0600 and not (0x2000 <= cp <= 0x206F) and cp != 0xFEFF


def keep_invisible(text, i):
    """True when an invisible character is doing a real job where it stands."""
    ch, cp = text[i], ord(text[i])
    before = text[i - 1] if i else ""
    after = text[i + 1] if i + 1 < len(text) else ""
    if cp in (0x200C, 0x200D):
        return bool(before and after) and _emoji_or_script(before) and _emoji_or_script(after)
    if cp in (0x200E, 0x200F, 0x061C):
        return any(unicodedata.bidirectional(c) in ("R", "AL") for c in text)
    if 0xE0000 <= cp <= 0xE007F:                       # flags such as England's
        j = i
        while j and 0xE0000 <= ord(text[j]) <= 0xE007F:
            j -= 1
        return ord(text[j]) == 0x1F3F4
    if cp in (0x00A0, 0x202F):                         # French: "Pourquoi ?", "10 000"
        return after in tuple("?!:;»%€") or before == "«" or (before.isdigit() and after.isdigit())
    return False


def _invisible_table(lex):
    table = {}
    for e in lex["invisible"]:
        parts = [int(p[2:], 16) for p in e["cp"].split("-")]
        for cp in range(parts[0], parts[-1] + 1):
            table[cp] = (e["cp"] + " " + e["name"], e["action"])
    return table


def pass_invisible(text, lex):
    table, out, hits = _invisible_table(lex), [], {}
    for i, ch in enumerate(text):
        name, action = table.get(ord(ch), (None, None))
        if name is None and unicodedata.category(ch) == "Cf":
            name, action = "other format character", "delete"
        if name is None or keep_invisible(text, i):
            out.append(ch)
            continue
        hits[(name, action)] = hits.get((name, action), 0) + 1
        if action == "space":
            out.append(" ")
    return "".join(out), [{"name": n, "action": a, "count": c} for (n, a), c in hits.items()]


def pass_typographic(text, lex):
    hits = []
    for e in lex["typographic"]:
        n = text.count(e["from"])
        if n:
            hits.append({"name": e["name"], "to": e["to"].strip(), "count": n})
    text = re.sub(r"(?m)^([ \t]*)[—–][ \t]*", r"\1- ", text)       # dash used as a bullet
    text = re.sub(r"(?<=\d)[ \t]*[—–][ \t]*(?=\d)", "-", text)     # 5–10
    text = re.sub(r"[ \t]*—[ \t]*|[ \t]+–[ \t]+", "\x01", text)    # dash used as a pause
    text = re.sub(r"\x01(?=[,.;:!?\n]|$)", "", text)
    text = re.sub(r"([,.;:!?])\x01", r"\1 ", text)
    text = text.replace("\x01", ", ")
    for e in lex["typographic"]:
        if e["from"] != "—":
            text = text.replace(e["from"], e["to"])
    return text, hits


def _pattern(term):
    return re.escape(term).replace(r"\ ", r"\s+")


def _match_case(src, repl):
    if len(src) > 1 and src.isupper():
        return repl.upper()
    return repl[0].upper() + repl[1:] if src[0].isupper() else repl


def pass_lexical(text, rules):
    hits = []
    for term in sorted(rules["drop"], key=len, reverse=True):
        # Only as a sentence opener. Mid-sentence, a deletion can break the grammar.
        pat = re.compile(r"(?im)(^[ \t]*|[.!?][ \t]+)" + _pattern(term)
                         + r"(?:[ \t]*[.!](?=\s|$)[ \t]*|[ \t]*[,:]?[ \t]+)([^\W\d_])?")
        text, n = pat.subn(lambda m: m.group(1) + (m.group(2) or "").upper(), text)
        if n:
            hits.append({"find": term, "replace": "(deleted)", "count": n})
    for e in sorted(rules["replace"], key=lambda e: len(e["find"]), reverse=True):
        pat = re.compile(r"\b(?:(an?)(\s+))?(" + _pattern(e["find"]) + r")\b", re.IGNORECASE)

        def sub(m, repl=e["replace"]):
            word = _match_case(m.group(3), repl)
            if not m.group(1):
                return word
            article = "an" if re.match(r"(?i)[aeio]|un", repl) else "a"
            return _match_case(m.group(1), article) + m.group(2) + word

        text, n = pat.subn(sub, text)
        if n:
            hits.append({"find": e["find"], "replace": e["replace"], "count": n})
    return re.sub(r"\n{3,}", "\n\n", text), hits


def protect(text):
    kept = []

    def stash(m):
        kept.append(m.group(0))
        return f"\x02{len(kept) - 1}\x03"

    return PROTECT_RE.sub(stash, text), kept


def restore(text, kept):
    return re.sub(r"\x02(\d+)\x03", lambda m: kept[int(m.group(1))], text)


def straight(text):
    return text.replace("’", "'").replace("‘", "'")


def scan_words(text, rules):
    """Judgement words. Returns [{find, count}]."""
    text, _ = protect(straight(text))
    found = []
    for term in rules["flag"]:
        n = len(re.findall(r"\b" + _pattern(term) + r"\b", text, re.IGNORECASE))
        if n:
            found.append({"find": term, "count": n})
    return found


def sentence_lengths(text):
    text = re.sub(r"(?:#\w+\s*)+$", "", text.strip())
    return [n for n in (len(re.findall(r"\w+(?:['’-]\w+)*", s)) for s in SENT_SPLIT.split(text)) if n]


def scan_structures(text, lex, rules):
    text, found = straight(text), []
    for s in lex["shared_structures"] + rules["structures"]:
        n = len(re.findall(s["regex"], text))
        if n:
            found.append({"id": s["id"], "name": s["name"], "count": n,
                          "weight": s["weight"], "fix": s["fix"]})
    return found


def humanize(text, lex, lang="auto"):
    text = text.replace("\r\n", "\n")
    lang = detect_lang(text) if lang == "auto" else lang
    rules = rules_for(lex, lang)
    text, invisible = pass_invisible(text, lex)
    text, kept = protect(text)
    text, typographic = pass_typographic(text, lex)
    text, lexical = pass_lexical(text, rules)
    text = restore(text, kept).strip() + "\n"
    return text, {"lang": lang, "invisible": invisible, "typographic": typographic,
                  "lexical": lexical, "flagged_words": scan_words(text, rules),
                  "structures": scan_structures(text, lex, rules)}


def render_report(rep, out=sys.stderr):
    fixed = sum(h["count"] for k in ("invisible", "typographic", "lexical") for h in rep[k])
    flags = len(rep["flagged_words"]) + len(rep["structures"])
    print(f"\nHUMANIZE REPORT  [{rep['lang']}]\n{fixed} fixed, {flags} left for you", file=out)
    for h in rep["invisible"]:
        print(f"  fixed  {h['count']}x {h['name']} -> {h['action']}", file=out)
    for h in rep["typographic"]:
        print(f"  fixed  {h['count']}x {h['name']} -> {h['to']}", file=out)
    for h in rep["lexical"]:
        print(f"  fixed  {h['count']}x {h['find']} -> {h['replace']}", file=out)
    for h in rep["flagged_words"]:
        print(f"  CHECK  {h['count']}x \"{h['find']}\": stock word, say it plainer if you can", file=out)
    for h in rep["structures"]:
        print(f"  CHECK  {h['count']}x {h['name']}: {h['fix']}", file=out)
    if rep["lang"] == "other":
        print("  note   not English or French: only passes 1 and 2 ran", file=out)
    print("", file=out)


def main():
    ap = argparse.ArgumentParser(description="Clean the machine habits out of a draft.")
    ap.add_argument("input", nargs="?", default="-", help="file, or - for stdin")
    ap.add_argument("-o", "--out", help="write the clean text here")
    ap.add_argument("--lang", choices=["auto", "en", "fr", "other"], default="auto")
    ap.add_argument("--report", action="store_true", help="print what changed, to stderr")
    ap.add_argument("--json", action="store_true", help="print {text, report} as JSON")
    ap.add_argument("--lexicon", default=LEX)
    args = ap.parse_args()

    if args.input == "-":
        raw = sys.stdin.read()
    else:
        with open(args.input, encoding="utf-8") as fh:
            raw = fh.read()
    clean, report = humanize(raw, load_lexicon(args.lexicon), args.lang)
    if args.json:
        print(json.dumps({"text": clean, "report": report}, indent=2, ensure_ascii=False))
        return
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(clean)
    else:
        sys.stdout.write(clean)
    if args.report:
        render_report(report)


if __name__ == "__main__":
    main()
