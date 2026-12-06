#!/usr/bin/env python3
"""Sentence-level checks for Kirmanckî text (Vate profile).

Flags candidates only. It never rewrites text and never guesses a correction
beyond the replacement the rule files themselves give. Every issue carries a
level:

  warn    a mechanical pattern that a written rule forbids and that
          real text rarely contains for another reason
  review  a pattern that is only a prompt for a human decision (hidden unless
          --review is given)

Checks (rule source in brackets):
  PRON-FORM    forbidden pronoun forms neyî eyî vê vî man şiman  [SKILL §1.3]
  PRON-CI      `ci` right after an ezafe head, i.e. possessive use  [morphology §2]
  PRON-MIN     `mi` after an ezafe head and before a copula/vowel word: min  [morphology §2]
  PRON-EY      `ey`/`aye` right after an ezafe head: xo or ey/aye?  [morphology §2]
  EZ-STACK     three or more consecutive -ê/-yê/-îşê nouns  [syntax §1]
  ORDER-POST   sentence starts with a postposition (ra, rê, der, reyde)  [morphology §4]
  ORDER-STACK  `bi ... ra` or `seba ... rê` stacked  [morphology §4]
  KURM-DI      `di X de` or `bi X re` frame  [SKILL §1.12]
  KURM-LEX     Kurmancî word from references/syntax_and_translation.md §2
  PUNCT-COMMA  comma next to ke, û, la, labelê, ge, hem, yan, ne  [SKILL §1.13]
  SEM-SEBAKE   `seba ke` repeated inside one sentence  [syntax §1]

Usage:
  python3 sentence_check.py --stdin [--review] < file.txt
  python3 sentence_check.py "Sentence one." "Sentence two."
"""
import argparse
import collections
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import word_check  # noqa: E402

REFS = HERE.parent / "references"

TOKEN_RE = re.compile(
    r"[^\W\d_](?:[\w'’-]*[^\W\d_])?|[^\W\d_]|\d+(?:[.,]\d+)*|[,;:]", re.UNICODE)
SPLIT_RE = re.compile(r"(?<=[.!?…])\s+(?=[A-ZÇŞÎÊÛ\"“«(–-])")
EZAFE_END = ("ê", "yê", "a", "ya", "anê", "îşê")
STACK_END = ("ê",)  # covers yê, îşê, anê
STACK_STOP = {"nê", "ê", "yê", "bê", "wa", "ke", "û", "la"}
POSTPOSITIONS_INITIAL = {"ra", "rê", "reyde"}
BO_VERB_NEXT = {",", ";", ":", ".", "û", "ke", "eke", "la", "labelê", "zî", "kî", "ki", "jî", "yan"}
SUBJECT_PRONOUNS = {"ez", "ti", "o", "a", "ma", "şima", "ê"}
MI_COPULA = {"a", "o", "ê", "ya", "yo", "yê", "bî", "bîye", "bîyo", "est", "estbî"}
POSTPOSITIONS = {"ra", "rê", "de", "der", "ro", "ya", "a", "reyde", "ser"}

# Forbidden pronoun forms (SKILL §1.3) with the obliques the pronoun table gives.
PRON_FORBIDDEN = {
    "neyî": "ney / naye / nînan (proximal demonstrative, oblique)",
    "eyî": "ey / aye / înan (distal demonstrative, oblique)",
    "vê": "nê",
    "vî": "nê",
    "man": "ma",
    "şiman": "şima",
}

COMMA_BEFORE = re.compile(
    r",\s*(ke|û|la|labelê|ge|hem|yan|ne)(?![\w'’-])", re.IGNORECASE)
COMMA_AFTER = re.compile(r"(?<![\w'’-])(ke|û|la|labelê)\s*,", re.IGNORECASE)


def load_kurmanci(path=REFS / "syntax_and_translation.md"):
    """Single-word entries of the ✗ → ✓ table, read from the reference file."""
    out = {}
    try:
        text = Path(path).read_text(encoding="utf-8")
    except OSError:
        return out
    section = text.split("## 2.", 1)[-1].split("## 3.", 1)[0]
    for line in section.splitlines():
        m = re.match(r"^\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*$", line)
        if not m or m.group(1).startswith(("✗", "-")):
            continue
        left = re.sub(r"\([^)]*\)", "", m.group(1).replace("`", ""))
        right = m.group(2).replace("`", "").strip()
        for part in (p.strip() for p in left.split(" / ")):
            if part and " " not in part:
                out[part.lower()] = right
    return out


class SentenceChecker:
    def __init__(self, dic=word_check.DEFAULT_DIC, aff=word_check.DEFAULT_AFF):
        self.chk = word_check.Checker(dic, aff)
        self.kurm = load_kurmanci()
        self._cache = {}

    # -- dictionary helpers -------------------------------------------------
    def analyses(self, tok):
        low = tok.lower()
        if low not in self._cache:
            found = self.chk._lookup(low)[1]
            self._cache[low] = [a for a in found if not a[2][1]]  # standard only
        return self._cache[low]

    def nounish(self, tok):
        return any(t.startswith("po:noun") or t == "po:adj"
                   for a in self.analyses(tok) for t in a[2][3])

    def head(self, tok):
        """Plausible ezafe head: a noun/adjective that is no verb form or postposition."""
        return (tok.lower() not in POSTPOSITIONS and self.nounish(tok)
                and not any("po:verb" in a[2][3] for a in self.analyses(tok)))

    # -- one sentence -------------------------------------------------------
    def check(self, sentence):
        issues = []

        def add(iid, level, span, message, suggest=None):
            item = {"id": iid, "level": level, "span": span, "message": message}
            if suggest:
                item["suggest"] = suggest
            issues.append(item)

        toks = TOKEN_RE.findall(sentence)
        low = [t.lower() for t in toks]
        n = len(toks)

        for i, t in enumerate(low):
            if t in PRON_FORBIDDEN:
                add("PRON-FORM", "warn", toks[i], "forbidden pronoun form",
                    PRON_FORBIDDEN[t])
            elif t in self.kurm:
                if t == "bo":
                    # Kirmanckî has no preposition `bo`: it is the bîyene verb or a leak.
                    nxt = low[i + 1] if i + 1 < n else ""
                    if not nxt or nxt in BO_VERB_NEXT:
                        continue
                    add("KURM-LEX", "review" if nxt in SUBJECT_PRONOUNS else "warn", toks[i],
                        "preposition `bo` does not exist in Kirmanckî; Kurmancî leakage unless it is the verb (bîyene)"
                        + (" (followed by a subject pronoun: may be a new sentence)"
                           if nxt in SUBJECT_PRONOUNS else ""), self.kurm[t])
                    continue
                known = self.chk.check(t).get("status") == "known"
                add("KURM-LEX", "review" if known else "warn", toks[i],
                    "Kurmancî word" + (" (also in the dictionary, check the context)" if known else ""),
                    self.kurm[t])

        for i in range(1, n):
            if low[i] == "ci" and low[i - 1].endswith(EZAFE_END) \
                    and self.head(toks[i - 1]) and (i + 1 >= n or low[i + 1] != "rê"):
                add("PRON-CI", "review", f"{toks[i-1]} {toks[i]}",
                    "`ci` is for the dative/goal only; for possession use xo or ey/aye")
            if low[i] in ("ey", "aye") and low[i - 1].endswith(EZAFE_END) \
                    and self.head(toks[i - 1]):
                add("PRON-EY", "review", f"{toks[i-1]} {toks[i]}",
                    "xo if the possessor is the subject of the sentence; ey/aye only for a different person")

        for i in range(1, n - 1):
            if low[i] == "mi" and low[i - 1].endswith(EZAFE_END) and self.head(toks[i - 1]) \
                    and low[i + 1] in MI_COPULA:
                add("PRON-MIN", "review", f"{toks[i-1]} {toks[i]} {toks[i+1]}",
                    "`mi` becomes `min` with the copula or a vowel-initial word "
                    "(`na dapîra min a`)", "min")

        if n and low[0] in POSTPOSITIONS_INITIAL:
            add("ORDER-POST", "review", toks[0],
                "postposition at the start of a sentence? (`ra`, `rê` may also be nouns: road; "
                "`ra - ray` reduplication); a postposition follows an oblique noun")
        for opener, closer in (("bi", "ra"), ("seba", "rê")):
            for i, t in enumerate(low):
                if t != opener:
                    continue
                for j in range(i + 1, min(n, i + 4)):
                    if low[j] in ",;:":
                        break
                    if low[j] == closer:
                        add("ORDER-STACK", "review", " ".join(toks[i:j + 1]),
                            f"`{opener}` ve `{closer}` together: the rule forbids stacking, "
                            "but `bi xo ra`, `seba ma rê` are common in real text; check the context")
                        break
        for opener, closer, iid in (("di", "de", "KURM-DI"), ("bi", "re", "KURM-DI")):
            for i, t in enumerate(low):
                if t != opener:
                    continue
                for j in (i + 2, i + 3):
                    if j < n and low[j] == closer and "," not in low[i:j]:
                        note = " (`di` may also be a number)" if opener == "di" else ""
                        add(iid, "review", " ".join(toks[i:j + 1]),
                            f"possible Kurmancî `{opener} X {closer}` pattern{note}",
                            f"X {'de' if closer == 'de' else 'rê / ra'}")
                        break

        run = []
        for i in range(n + 1):
            ok = (i < n and len(low[i]) > 2 and low[i].endswith(STACK_END)
                  and low[i] not in STACK_STOP and (not run or low[i] != low[run[-1]])
                  and self.nounish(toks[i]))
            if ok:
                run.append(i)
            else:
                if len(run) >= 3:
                    add("EZ-STACK", "review", " ".join(toks[k] for k in run),
                        "three or more consecutive -ê nouns; rewrite as a finite clause "
                        "(a simple -ê ezafe is free in titles)")
                run = []

        if sum(1 for i in range(n - 1) if low[i] == "seba" and low[i + 1] == "ke") >= 2:
            add("SEM-SEBAKE", "warn", "seba ke … seba ke",
                "in chained purpose clauses `seba ke` appears only once")

        if "hende" not in low:
            for rx in (COMMA_BEFORE, COMMA_AFTER):
                for m in rx.finditer(sentence):
                    add("PUNCT-COMMA", "warn", m.group(0).strip(),
                        "no comma next to conjunctions (exception: parenthetical `ke` clause)")
        else:
            for m in COMMA_BEFORE.finditer(sentence):
                add("PUNCT-COMMA", "warn", m.group(0).strip(),
                    "no comma next to conjunctions (exception: parenthetical `ke` clause)")

        return issues


def split_sentences(text):
    out = []
    for block in re.split(r"\n\s*\n|\n", text):
        block = block.strip()
        if block:
            out.extend(s.strip() for s in SPLIT_RE.split(block) if s.strip())
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("sentences", nargs="*")
    ap.add_argument("--stdin", action="store_true")
    ap.add_argument("--review", action="store_true",
                    help="also show review-level prompts (more noise)")
    args = ap.parse_args(argv)

    sentences = []
    for s in args.sentences:
        sentences.extend(split_sentences(s))
    if args.stdin:
        sentences.extend(split_sentences(sys.stdin.read()))
    if not sentences:
        ap.error("give sentences or --stdin")

    sc = SentenceChecker()
    flagged, counts = [], collections.Counter()
    for n, s in enumerate(sentences, 1):
        issues = [i for i in sc.check(s) if args.review or i["level"] == "warn"]
        for i in issues:
            counts[i["id"]] += 1
        if issues:
            flagged.append({"n": n, "text": s, "issues": issues})
    json.dump({"sentences": len(sentences), "flagged": len(flagged),
               "by_id": dict(counts), "results": flagged},
              sys.stdout, ensure_ascii=False, indent=1)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
