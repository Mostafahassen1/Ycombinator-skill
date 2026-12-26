"""Build blind sets for the 3-agent partner panel.

Usage: python panel_build.py --labels-dir <hidden dir outside evals/>
Writes:
  panel/set_ycnonyc.md     YC vs non-YC startups (Show HN launches), same neutral format, 10 hidden duplicates
  panel/set_outcomes.md    the 2024-2026 outcome set (copied from backtest_2024_26/blind.md)
  <labels-dir>/ycnonyc_labels.json  answer key: source (yc/nonyc), duplicate pairs
Graders only ever see panel/*.md.
"""
import argparse
import html
import json
import os
import random
import re
import shutil
import sys
from urllib.parse import urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
from yc_evidence import load  # noqa: E402

HN_NOISE = re.compile(r"\b(hn|show hn|hacker news|hey (all|everyone|folks)|hi (all|everyone|folks)|i'?m |we'?re [A-Z]\w+ and |"
                      r"my name|co-?founders?|feedback|would love|love to hear|happy to answer|check it out|try it|demo|launch(ed|ing)? today|"
                      r"thanks|thank you|contribut|i love|we just|open.sourced|github|stars|side project|wanted to share|curious|"
                      r"\bppl\b|lmk|ask me|comments|upvote|here'?s (how|what|why)|a while ago|recently)\b", re.I)
YC_NOISE = re.compile(r"y ?combinator|\byc\b|backed by|raised|funding|customers like|companies like|used by|trusted by|"
                      r"\d+\+? (teams|companies|customers)|we'?re hiring|join us|team of|phd|ex-|former", re.I)
DESCRIPTIVE = re.compile(r"\b(is|helps|lets|enables|builds|provides|automates|turns|platform|tool|api|app|software|service)\b", re.I)


FIRST_PERSON = re.compile(r"\b(i|i'm|i've|i'd|my|me|tbh|lol)\b", re.I)


def neutral(headline, body, names, noise, max_chars=260):
    """Same shape for every item, whatever its source: '<headline>. <1-2 descriptive sentences>'.
    Forum chatter, first-person sentences, names and traction claims are removed; we/our -> [Company]/its."""
    def scrub(s):
        s = html.unescape(re.sub(r"<[^>]+>|https?://\S+|\[\d+\]|\(\s*\)", " ", s or ""))
        s = re.sub(r"\b(we'?re|we are) (building|making|creating)\b", "[Company] builds", s, flags=re.I)
        s = re.sub(r"\bwe (build|make|help|let|provide|offer|turn|automate)\b", r"[Company] \1s", s, flags=re.I)
        s = re.sub(r"\bwe\b", "[Company]", s, flags=re.I)
        s = re.sub(r"\bour\b", "its", s, flags=re.I)
        s = re.sub(r"\bus\b", "[Company]", s)
        for n in all_names:
            s = re.sub(r"\b" + re.escape(n) + r"\b", "[Company]", s, flags=re.I)
        s = re.sub(r"[!🚀✨🔥👋😊🙏]+", ".", s)
        return " ".join(s.split()).strip(" .-–—:")

    all_names = [n for n in list(names) + [n.split()[0] for n in names if n and len(n.split()[0]) > 3] if n and len(n) > 2]
    head = scrub(headline)
    sents = [scrub(s) for s in re.split(r"(?<=[.!?])\s+|\n+", body or "") if s.strip()]
    sents = [s for s in sents if s and not noise.search(s) and not FIRST_PERSON.search(s) and len(s) > 25]
    out = head + "."
    for s in sents:
        if s.lower()[:40] == head.lower()[:40]:
            continue
        if len(out) + len(s) + 2 > max_chars:
            break
        out += " " + s.rstrip(".") + "."
        if out.count(".") >= 3:
            break
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--labels-dir", required=True)
    ap.add_argument("--n", type=int, default=50)
    ap.add_argument("--seed", type=int, default=41)
    a = ap.parse_args()
    rnd = random.Random(a.seed)
    os.makedirs(os.path.join(HERE, "panel"), exist_ok=True)
    os.makedirs(a.labels_dir, exist_ok=True)

    yc = load()
    yc_domains = {urlparse(c.get("website") or "").netloc.replace("www.", "") for c in yc if c.get("website")}
    yc_pool = [c for c in yc if any(y in (c.get("batch") or "") for y in ("2024", "2025", "2026"))
               and len(c.get("long_description") or "") >= 200]
    nonyc = [x for x in json.load(open(os.path.join(HERE, "panel", "nonyc_pool.json"), encoding="utf-8"))
             if urlparse(x["url"]).netloc.replace("www.", "") not in yc_domains]

    items = []
    for c in rnd.sample(yc_pool, a.n + 10):  # oversample: some get dropped by the quality filter
        names = [c["name"]] + (c.get("former_names") or [])
        body = neutral(c.get("one_liner") or "", c.get("long_description"), names, YC_NOISE)
        items.append({"src": "yc", "ref": c["name"], "year": c["batch"][-4:], "text": body})
    for x in rnd.sample(nonyc, a.n * 3):
        parts = re.split(r"\s[–—\-|]\s|:\s", x["title"], maxsplit=1)
        name = parts[0].strip()
        headline = parts[1] if len(parts) > 1 and len(parts[1]) > 12 else x["title"]
        if FIRST_PERSON.search(headline):
            continue  # "I made X because..." headlines can't be neutralized
        body = neutral(headline, x["text"], [name], HN_NOISE)
        items.append({"src": "nonyc", "ref": x["title"][:60], "year": x["year"], "text": body})
    # Drop items with no real product description left after cleaning (pure chatter).
    items = [i for i in items if len(i["text"]) >= 90 and DESCRIPTIVE.search(i["text"])]
    ycs = [i for i in items if i["src"] == "yc"][: a.n]
    non = [i for i in items if i["src"] == "nonyc"][: a.n]
    items = ycs + non

    # 10 hidden duplicates (5 YC, 5 non-YC) to measure each grader's consistency.
    dups = rnd.sample([i for i in items if i["src"] == "yc"], 5) + rnd.sample([i for i in items if i["src"] == "nonyc"], 5)
    rows = items + [dict(d, dup_of=d["ref"]) for d in dups]
    rnd.shuffle(rows)

    labels, lines = {}, ["# Blind set A", "",
                         "Each item is a startup idea in a neutral format. Grade every item with the rubric.", ""]
    for k, r in enumerate(rows, 1):
        labels[k] = {"src": r["src"], "ref": r["ref"], "dup_of": r.get("dup_of")}
        lines += [f"**{k}.** ({r['year']}) {r['text']}", ""]
    open(os.path.join(HERE, "panel", "set_ycnonyc.md"), "w", encoding="utf-8").write("\n".join(lines))
    json.dump(labels, open(os.path.join(a.labels_dir, "ycnonyc_labels.json"), "w", encoding="utf-8"), indent=1)

    src = os.path.join(HERE, "backtest_2024_26", "blind.md")
    txt = open(src, encoding="utf-8").read().replace("# Blind backtest set", "# Blind set B")
    open(os.path.join(HERE, "panel", "set_outcomes.md"), "w", encoding="utf-8").write(txt)
    yc_n = sum(1 for r in rows if r["src"] == "yc")
    print(f"Set A: {len(rows)} items ({yc_n} YC, {len(rows) - yc_n} non-YC, incl. 10 duplicates). Set B: outcome set copied.")


if __name__ == "__main__":
    main()
