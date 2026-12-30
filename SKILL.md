---
name: zazaki-kirmancki-vate
version: "1.4.0"
description: Kirmanckî (Zazakî) spell checking, grammar checking, and translation from Turkish or English into Zazaki. Based on the Vate standard (Version 1); uses a verb database and dictionary scripts for irregular and inflected verbs. Triggers on Zazaki, writing Zazaki (nustis, açarne, newe ra binuse), Kirmanckî, Zazakî, Vate standard, Kirmanckî proofreading, Zazaki translation, verb conjugation (Turkish keywords - Zazaca, Kırmancca, Vate standardı, Kirmanckî yazım, Zazaki çeviri, fiil çekimi).
---

# Kirmanckî (Zazakî) Vate standard

This skill proofreads and translates Kirmanckî texts according to the Vate standard (*ziwano nuştekî*). It works to the unified written standard, not to a single dialect.

- **Profile:** `zza-Latn-v03-vate`. Dialect-specific suffixes have been removed. If you see a dialect form in the user's text, flag it; verify the standard equivalent against the dictionary, and ask if you do not know it.
- **Notation:** `✓ correct | ✗ wrong`
- **Sources:** Vate *Rastnuştişê Kirmanckî* (2005), translation-editing rules, and the writing guide in `references/writing_guide.md` (a Zazaki teacher's corrections). Thanks to Deniz Gündüz, Mehmet Ölmez and Muzafer Xeylanij.

## 1. Quick rules (apply in every reply)

1. **Characters:** Only the 31 letters. `ğ, ü, ö, İ, ı` and the apostrophe (`’`) are forbidden. The apostrophe is allowed only for elision and for suffixes on uppercase abbreviations. ✓ `Îstanbul`, `KIRMANCKÎ` ✗ `İstanbul`, `KİRMANCKİ`.
2. **`îy`:** At a suffix boundary (stem ending in `i/î` + a suffix beginning with `y-`) write `î` (`bîyene`, `dîyin`); `iy` is forbidden. Spelling inside a stem follows the dictionary (`tiya`, `biya`, `niyo` are standard in the dictionary).
3. **Pronouns:** If the possessor is the direct-case subject of the clause, use `xo`; if it is the subject of the previous sentence, use `ey` (M) / `aye` (F); use `ci` only for the dative. ✗ `neyî, eyî, vê, vî, man, şiman`. `mi` becomes `min` before a vowel and when it takes a suffix or the copula: `dapîra mi` → `na dapîra min a`.
4. **Ezafe:** A single block, right to left. The modifying noun comes before the adjective. In a list `X, Y û Z` only the last item takes inflection. Plural agreement: `-anê ... -an`.
5. **Ergativity:** In transitive past tenses the subject is **oblique** and the verb agrees with the object (`Mi nan werd`, `Mi saye werde`, `Mi sayî werdî`). In intransitive ones the subject is **direct**.
6. **Single-event past:** Use `kerd, da, va`. The `-o` participle is not used as a finite verb (`kerdo` ✗). `kerdo, vato, dano` exist in the dictionary; whether one stands in a finite past position is decided from the context, and the script does not flag it.
7. **Subjunctive:** 2SG `-e` or `-î` (`bikere`, `bikerî`), 1PL `-ê` or `-îme`. `-î` exists in the subjunctive; **there is no `-î` in the imperative** (`biker / bikere`, `meke`).
8. **Negation:** `nê-` (negative); `me-` (prohibition, direct imperative, negative potential). Indirect imperative `Wa nêro`.
9. **Suffixes:** For masculine, feminine and plural ezafe and for definiteness, see `references/morphology.md`. `-ên` marks "made of", `-in` marks "containing". `-în` is forbidden **as a suffix**; stem-final `-în` is in the dictionary (`bîn, çîn, dîn, senîn`).
10. **Abstract nouns:** `-îye` (`azadîye`). `-ey` is forbidden as an abstract-noun suffix; stem-final `-ey` is in the dictionary (`qisey, biney, serey, namey`).
11. **Superlative:** `tewr`. Comparative: `-êr / -yêr`. In the southern dialect `-êr` can also be an indefiniteness suffix (`keynekêr`).
12. **Kurmancî leakage:** Detect `bo` (when it is not a verb form), `şax, mijar, gelek, parastene` and the `di X de` pattern, and replace them with the standard form (`references/syntax_and_translation.md` §2). `labelê`, `la`, `ne...ne` and `bo` as a verb form (`bîyene`) are Kirmanckî; do not flag them. `bi, di, ez` also exist in Kirmanckî; do not flag them on their own, only check the context inside a Kurmancî pattern (`bi X re`, `di X de`).
13. **Comma ban:** No comma is placed before or after `ke, û, la, labelê, hem...hem, yan...yan, ne...ne`, or before or after serial verbs.

## 2. Which script to use when

Do not load large databases into the context. Run the query scripts and use only the returned result.

| Need | Command |
|---|---|
| Full paradigm of a verb (lemma) | `python3 scripts/verb_lookup.py LEMMA` |
| Which verb an inflected form belongs to | `python3 scripts/verb_lookup.py FORM` |
| A specific tense slot | `python3 scripts/verb_lookup.py FORM --slot past` |
| Is the word in the dictionary, does it have a standard equivalent | `python3 scripts/word_check.py WORD` |
| Scan a whole text | `echo "text" \| python3 scripts/word_check.py --stdin` |
| Summary of a long text | `python3 scripts/word_check.py --stdin --summary < file.txt` |
| Sentence-level check (pronouns, ezafe stacks, postposition order, commas, Kurmancî) | `echo "text" \| python3 scripts/sentence_check.py --stdin` |
| Same check, with noisy hints | `python3 scripts/sentence_check.py --stdin --review` |

- `word_check.py` resolves each word as a dictionary stem plus `.aff` prefix/suffix (inflected forms also come out as `known`). Statuses: `known` (`stem` and `affix` fields), `variant` (the standard equivalent is in the `standard` field), `nonstandard` (no standard form), `dialect` (a dialect suffix that is not in the Vate profile; the standard form is in the `suggest` field, e.g. `kenû` → `keno`), `unknown`. `unknown` is not an error, just an unknown word; do not suggest a correction, ask.
- Flags are record-based: words that have both a standard and a nonstandard record, such as `nê, û, de, ey`, are not counted as `variant` if they have a standard analysis.
- The `chars` field in the output reports characters outside the 31 letters (`ğ ü ö ı İ ’`). This is expected in quotations and in foreign names written in Latin letters; Turkish names are transliterated (`Göktaş→Goktaş`); in a Kirmanckî word it counts as an error.
- For long texts use `--summary`: it returns status counts and the most frequent problems.
- The same inflected form can belong to more than one lemma. Choose by context; say so if it is unclear.
- `sentence_check.py` only flags; it invents no corrections, and it returns only the sentences with findings. The default output is the `warn` level (a pattern that a written rule forbids). `--review` adds hints that need a look at the context (`PRON-EY`, `PRON-CI`, `PRON-MIN`, `EZ-STACK`, `ORDER-POST`, `ORDER-STACK`, `KURM-DI`, and Kurmancî words that are also in the dictionary). `word_check.py` counts forbidden pronouns such as `neyî, eyî, man, şiman` as `known`; `sentence_check.py` is what catches them.
- `sentence_check.py` does not check ergativity (direct or oblique subject): the transitivity tags in the dictionary are not reliable. Check it by hand with the §6 checklist.

## 3. Reference files

**Source order (when sources disagree):** (1) decisions recorded in this skill, including the corrections in `references/writing_guide.md` (the latest correction wins); (2) the Vate dictionary, ferheng.vate.com.tr (the local `.dic` is a snapshot and may lag behind it); (3) Vate *Rastnuştişê Kirmanckî* and ferheng.vate.com.tr/rastnustis; (4) M. Malmîsanij's writings, the first model of standard usage among authors; (5) other Vate magazine articles and the VAC corpus, for usage and regional forms only. If two of (2)–(4) disagree, show both and ask; do not choose silently. The standard is the basis; regional forms are recognised, not adopted (`references/dialects.md`).

| File | When to read |
|---|---|
| `references/orthography.md` | Spelling, capitalization, dates, punctuation, word boundaries, compound verbs |
| `references/morphology.md` | Suffixes, pronouns, noun inflection, ezafe, gender, numerals, postpositions |
| `references/verbs.md` | Verb inflection, ergativity, subjunctive and imperative, passive, idioms |
| `references/syntax_and_translation.md` | Translation strategy, Kurmancî vocabulary, colophon and institution terms |
| `references/dialects.md` | Regional forms (Dêrsim, Palî, Gimgim …) with their standard equivalents, sources, and forms that look regional but are standard |
| `references/writing_guide.md` | Writing, translating or editing a Zazaki text: rewrite method, case and ergative slips, names, gender, Turkish→Zazaki words, forms to replace, "sounding like a person". Wins over other files where they differ |

## 4. Proofreading workflow

1. Read the text sentence by sentence. Check the rules for capitalization, dates, apostrophes and commas.
2. For every verb, verify the paradigm with `verb_lookup.py`. If there is an inflection error, give the correct form together with the slot name.
3. Check the words in the text with `word_check.py --stdin`. Flag the `variant` and `nonstandard` ones.
4. Run `sentence_check.py --stdin`. Fix the `warn` findings. Check the ezafe and pronoun decisions yourself (`xo / ey-aye / ci`, plural agreement, ergativity); the script catches only some of them. If there is a stack of three or more `-ê/-yê/-îşê`, convert it into a finite clause.
5. Give corrections **only** as the changed sentences. Do not rewrite the whole text.

## 5. Translation workflow

0. Read `references/writing_guide.md` first: do not translate word for word, rewrite the content as a Zazaki writer would tell it. Mark unsure, coined and Turkish-rooted words in **bold**.

1. Examine the source sentence for noun-verb stacks and passive constructions.
2. Choose the verbs from the paradigm; make the ergative subject and the object agreement correct.
3. Apply the ezafe, pronoun and suffix rules.
4. Run the §6 checklist for the spelling and Kurmancî checks.

## 6. Pre-output checklist

1. **Characters:** No `İ, Ü, Ö, Ğ, ı`? No `’` in a proper name or a date?
2. **Pronouns:** Does every third-person pronoun follow the `xo` / `ey-aye` / `ci` distinction?
3. **Ezafe:** Right to left, and the modifier before the adjective? In `X, Y û Z` only the last item inflected? Is the `-anê ... -an` agreement complete?
4. **Proper names and gender:** Were `-o→-yî`, `-î→-yê`, `-a→bare` applied? `kultur, edebîyat, hêz` are masculine; `festîval, xebat` are feminine.
5. **Ergativity:** In a transitive past, is the subject oblique and does the verb agree with the object? In an intransitive past and in the subjunctive, is the subject direct?
6. **Verbs:** No `-o` participle in a single-event past? In the subjunctive 2SG `-e` or `-î`, 1PL `-ê` or `-îme`? No `-î` in the imperative? Verb-initial order (`kerd berz`)?
7. **Syntax:** Were stacks of three or more `-ê/-yê/-îşê` rewritten with a finite verb? Were connectors used in relative patterns?
8. **Kurmancî:** None of the words from §2 left (`bo` when not a verb, `şax, mijar, gelek, parastene, di X de`)?
9. **Postpositions:** Is the noun before `de, ra, rê, reyde, ser o` in the oblique, and does no postposition follow a verb?
10. **Copula:** Was the feminine `-e` dropped before the copula (`cuya demokratîk a`)?
11. **Facts and style:** Do all numbers, names and quotations match the source? Does no sentence mirror the source sentence? Are unsure and coined words in bold?

## 7. Decisions (for the Vate standard)

- `asinên` and `asinin` are both correct.
- `-êr` is a comparative suffix in the north and an indefiniteness suffix in the south.
- `-dar` (possession) is valid.
- In the subjunctive `-î` is valid (`bikerî`, `bivînî`); there is no `-î` in the imperative. `-îme` stays. The rule is about the suffix; the stem is as in the dictionary.
- `mekerdêne`: negative potential, the `me-` prefix without a circumflex.
- **1PL: prefer `-ê` over `-îme`** in our own texts and translations (present and subjunctive): ✓ `Ma nêkenê`, `ma nêmusenê`, `bikerê` ✗ `nêkenîme`. Both are valid in the Vate standard; `-îme` is typical of the Dêrsim dialect. When proofreading someone else's text, do not flag `-îme`; mention the preference only if asked.
- **"How are you?" uses `senîn`, not `senî`** (Vate dictionary, entry "Nasılsın, iyi misin"). ✓ `Ti senîn î, weş î?` (to a man) · `Ti senîn a, weş a?` (to a woman) · `Şima senîn ê?` (plural) ✗ `Ti senî yî?`. `senî` is the manner adverb with a verb (`Ti senî pîyê xo ra wina vanî?`). `word_check.py` accepts both words, so check this by hand.
- **`vewre` (snow) is feminine; intransitive past verbs agree with it** (Vate dictionary, entry "kar"). `varayene`: preterite `vara` (M) / `varaye` (F) / `varayî` (PL); perfect `varayo` / `varaya` / `varayê`. ✓ `Vewre varaye.` (it snowed) · `Vewre varaya.` (it has snowed) ✗ `Vewre vara.` `verb_lookup.py` returns only the bare stem (`vara`); apply the gender agreement by hand.
- **Thursday:** `panşeme` (Vate dictionary) and `pancşeme` (writing guide) are both accepted; keep one form through a text.

The detailed decision log is not part of this repository; for the version history see the Version history section of `README.md`.
