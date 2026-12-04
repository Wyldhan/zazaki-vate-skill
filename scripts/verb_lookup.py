#!/usr/bin/env python3
"""Look up a Kirmanckî verb by lemma or by any inflected form.

Prints JSON. Model-independent: any tool that can run Python can use it.

Usage:
  python3 verb_lookup.py LEMMA_OR_FORM [--data DIR]
  python3 verb_lookup.py --slot past kerd         # restrict to one slot

Output: {"matches": [{"lemma": ..., "slot": ..., "form": ..., "gloss_tr": ...}]}
If the argument is a lemma, the full paradigm is returned instead.
"""
import argparse
import json
import sys
from pathlib import Path

DEFAULT_DATA = Path(__file__).resolve().parent.parent / "data" / "verbs.json"


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))["verbs"]


def form_text(item):
    return item["form"] if isinstance(item, dict) else item


def lookup(verbs, query, slot=None):
    if query in verbs:
        entry = verbs[query]
        paradigm = {
            name: [form_text(f) for f in forms]
            for name, forms in entry["forms"].items()
            if slot is None or name == slot
        }
        return {"lemma": query, "gloss_tr": entry["gloss_tr"],
                "irregular": entry["irregular"], "paradigm": paradigm}

    matches = []
    for lemma, entry in verbs.items():
        for name, forms in entry["forms"].items():
            if slot is not None and name != slot:
                continue
            for item in forms:
                if form_text(item) == query:
                    matches.append({"lemma": lemma, "slot": name, "form": query,
                                    "gloss_tr": entry["gloss_tr"]})
    return {"matches": matches}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("query")
    parser.add_argument("--slot", default=None)
    parser.add_argument("--data", default=str(DEFAULT_DATA))
    args = parser.parse_args(argv)
    result = lookup(load(args.data), args.query, args.slot)
    json.dump(result, sys.stdout, ensure_ascii=False, indent=1)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
