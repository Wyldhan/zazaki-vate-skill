#!/usr/bin/env python3
"""Check Kirmanckî words against the Vate-profile dictionary and affix file.

Affix-aware: every token is analysed as stem + prefix/suffix using the rules in
data/zza-Latn-v03-vate.aff (Hunspell format, single-char flags, cross products).
Flags are evaluated per dictionary record, so a word that has both a standard
and a non-standard record (e.g. "nê", "û", "de") is never reported as a variant
when a standard analysis exists.

Status per token:
  known        at least one standard analysis (stem or stem+affix)
  variant      only non-standard analyses; "standard" lists the replacements
  nonstandard  only non-standard analyses and no replacement recorded
  dialect      not analysable, but a dialect ending maps to a known standard
               form (see DIALECT below); "suggest" holds the standard form
  unknown      nothing found. Not an error; never guess a correction, ask.

Every result also carries "chars" when the token holds characters outside the
31-letter alphabet (ğ ü ö ı İ and apostrophes); proper nouns are the usual
reason, the caller decides.

Usage:
  python3 word_check.py WORD [WORD ...] [--dic PATH] [--aff PATH]
  echo "text" | python3 word_check.py --stdin
  python3 word_check.py --stdin --summary < file.txt   # counts + top problems
"""
import argparse
import collections
import json
import re
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
DEFAULT_DIC = DATA / "zza-Latn-v03.dic"
DEFAULT_AFF = DATA / "zza-Latn-v03-vate.aff"
TOKEN_RE = re.compile(r"[^\W\d_](?:[\w'’-]*[^\W\d_])?|[^\W\d_]", re.UNICODE)
FOREIGN_CHARS = re.compile(r"[ğĞüÜöÖıİ'’]")

# Dialect endings the Vate profile does not accept. Tried in order; the first
# whose rewritten form is known wins. (ending, standard ending, note)
DIALECT = [
    ("ûne", "ene", "-ûne -> -ene"),
    ("ûn", "an", "plural -ûn -> -an"),
    ("û", "o", "3sg present -û -> -o"),
    ("û", "e", "-û -> -e"),
    ("îyêno", "îyayêne", "passive -îyêno -> -îyayêne"),
    ("îne", "ene", "-îne -> -ene"),
    ("în", "ene", "infinitive -în -> -ene"),
    ("i", "e", "-i -> -e"),
    ("ey", "î", "-ey -> -î"),
    ("y", "", "final -y dropped"),
]


def load_dic(path):
    """stem -> list of records (flags, nosuggest, al, tags)."""
    stems = collections.defaultdict(list)
    with Path(path).open(encoding="utf-8") as fh:
        next(fh, None)
        for raw in fh:
            parts = raw.split()
            if not parts:
                continue
            head, tags = parts[0], parts[1:]
            word, flags = head.split("/", 1) if "/" in head else (head, "")
            nosuggest = "!" in flags
            flags = flags.replace("!", "")
            al = next((t[3:] for t in tags if t.startswith("al:")), None)
            stems[word].append((flags, nosuggest, al, tags))
    return stems


def load_aff(path):
    """Return (suffix rules, prefix rules) indexed by the added string."""
    sfx = collections.defaultdict(list)
    pfx = collections.defaultdict(list)
    cross = {}
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.startswith("#"):
            continue
        p = line.split()
        if len(p) < 4 or p[0] not in ("SFX", "PFX"):
            continue
        if p[3].isdigit():  # header: KIND FLAG Y|N COUNT
            cross[(p[0], p[1])] = p[2] == "Y"
            continue
        if len(p) < 5:
            continue
        kind, flag, strip, add, cond = p[:5]
        strip = "" if strip == "0" else strip
        add = add.split("/")[0]
        add = "" if add == "0" else add
        rx = None if cond == "." else re.compile(cond + "$" if kind == "SFX" else "^" + cond)
        rule = (flag, strip, add, rx, cross.get((kind, flag), True))
        (sfx if kind == "SFX" else pfx)[add].append(rule)
    return sfx, pfx


class Checker:
    def __init__(self, dic=DEFAULT_DIC, aff=DEFAULT_AFF):
        self.stems = load_dic(dic)
        self.sfx, self.pfx = load_aff(aff)
        self.sl = sorted({len(a) for a in self.sfx})
        self.pl = sorted({len(a) for a in self.pfx})

    def _with_flag(self, stem, flag):
        return [r for r in self.stems.get(stem, ()) if flag in r[0]]

    def _suffixed(self, word):
        """Yield (stem, record, flag, add) for suffix analyses of word."""
        for k in self.sl:
            if k > len(word):
                continue
            add = word[len(word) - k:] if k else ""
            for flag, strip, _a, rx, cr in self.sfx.get(add, ()):
                stem = word[:len(word) - k] + strip
                if rx and not rx.search(stem):
                    continue
                for rec in self._with_flag(stem, flag):
                    yield stem, rec, flag, add, cr

    def analyse(self, token):
        out = [(token, "", r) for r in self.stems.get(token, ())]
        out += [(s, "-" + a, r) for s, r, _f, a, _c in self._suffixed(token)]
        for k in self.pl:
            if k > len(token):
                continue
            add = token[:k]
            for flag, strip, _a, rx, cr in self.pfx.get(add, ()):
                rest = strip + token[k:]
                if rx and not rx.search(rest):
                    continue
                out += [(rest, add + "-", r) for r in self._with_flag(rest, flag)]
                if cr:
                    for stem, rec, f2, a2, c2 in self._suffixed(rest):
                        if c2 and flag in rec[0]:
                            out.append((stem, add + "-…-" + a2, rec))
        return out

    def _lookup(self, token):
        for form in (token, token.lower()):
            found = self.analyse(form)
            if found:
                return form, found
        return token, []

    def check(self, token):
        res = {"word": token}
        if FOREIGN_CHARS.search(token):
            res["chars"] = "".join(sorted(set(FOREIGN_CHARS.findall(token))))
        form, found = self._lookup(token)
        if found:
            std = [a for a in found if not a[2][1]]
            if form != token:
                res["casing"] = "matched lowercase"
            if std:
                stem, affix, rec = std[0]
                res.update(status="known", stem=stem, affix=affix, tags=rec[3][:4])
            else:
                als = sorted({a[2][2] for a in found if a[2][2]})
                res["status"] = "variant" if als else "nonstandard"
                if als:
                    res["standard"] = als[0] if len(als) == 1 else als
                res["stem"] = found[0][0]
            return res
        low = token.lower()
        # Subjunctive -î is valid (not in the imperative): accept STEM-î when
        # STEM-e is a subjunctive form of a verb.
        if low.endswith("î"):
            _f, hit = self._lookup(low[:-1] + "e")
            if any(not a[2][1] and "is:subjunctive_stem" in a[2][3] for a in hit):
                res.update(status="known", stem=hit[0][0], affix="-î (subjunctive)",
                           tags=["po:verb", "is:subjunctive_stem"])
                return res
        for end, new, note in DIALECT:
            if len(low) > len(end) + 1 and low.endswith(end):
                cand = low[:len(low) - len(end)] + new
                _f, hit = self._lookup(cand)
                if any(not a[2][1] for a in hit):
                    res.update(status="dialect", suggest=cand, note=note)
                    return res
        res["status"] = "unknown"
        return res


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("words", nargs="*")
    ap.add_argument("--stdin", action="store_true")
    ap.add_argument("--summary", action="store_true",
                    help="aggregate counts and the most frequent problems")
    ap.add_argument("--top", type=int, default=50)
    ap.add_argument("--dic", default=str(DEFAULT_DIC))
    ap.add_argument("--aff", default=str(DEFAULT_AFF))
    args = ap.parse_args(argv)

    tokens = list(args.words)
    if args.stdin:
        tokens.extend(TOKEN_RE.findall(sys.stdin.read()))
    if not tokens:
        ap.error("give words or --stdin")

    chk = Checker(args.dic, args.aff)
    if not args.summary:
        json.dump({"results": [chk.check(t) for t in tokens]}, sys.stdout,
                  ensure_ascii=False, indent=1)
        sys.stdout.write("\n")
        return 0

    freq = collections.Counter(tokens)
    status = collections.Counter()
    probs = {k: collections.Counter() for k in ("variant", "nonstandard", "dialect", "unknown", "chars")}
    for tok, n in freq.items():
        r = chk.check(tok)
        status[r["status"]] += n
        if r["status"] != "known":
            key = tok if r["status"] in ("unknown", "nonstandard") else (
                tok + " -> " + str(r.get("standard") or r.get("suggest")))
            probs[r["status"]][key] += n
        if "chars" in r:
            probs["chars"][tok] += n
    summary = {"tokens": len(tokens), "types": len(freq), "status": dict(status)}
    for k, c in probs.items():
        summary[k] = {"types": len(c), "tokens": sum(c.values()), "top": c.most_common(args.top)}
    json.dump(summary, sys.stdout, ensure_ascii=False, indent=1)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
