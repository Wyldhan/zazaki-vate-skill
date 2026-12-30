# Verb system, ergativity and syntax

## 1. Using the database

Do not guess for irregular and inflected verbs. Query the table:

```
python3 scripts/verb_lookup.py kerdene            # lemma: full paradigm
python3 scripts/verb_lookup.py kerd               # inflected form: which lemma/tense
python3 scripts/verb_lookup.py mekerdêne --slot potential_neg
```

Each verb has 13 slots: `verbal_noun, past, past_neg, imperfect, imperfect_neg, potential, potential_neg, pluperfect, pluperfect_neg, present, present_neg, imperative, imperative_neg`. If a slot has more than one form, all of them are valid variants. The context decides which one to use.

The source table is parsed in three ways:
- A single-word lemma with a slash (`bîyene/bîyayene`) → `bîyene` is the lemma, `bîyayene` an alternative lemma.
- A multi-word lemma (`çarix/çarixî deştene`) is not split; the whole string is the key.
- If the same lemma appears in two rows with a different spelling, the alternatives are merged and the change is recorded in the version history in `README.md`.

## 2. Verb rules

### Present / habitual
- `-rd → -n-` (`ken-, wen-, ben-`), `-end → -anen-` (`wanen-`), `-a → -en-` (`bermen-`).
- Irregulars: `ameyene → ên-/yen-`, `şîyene → şon-/şin-`, `dîyene → vînen-`, `girewtene → gen-/gên-`.
- Endings: `ez -a`, `ti -î (M) / -a (F)`, `o -o`, `a -a`, `ma -îme/-ê/-î` (`-îme` in narrative, `-ê` in formal correspondence), `şima/ê -ê/-î`.
- Negative of `ameyene`: `nîno / nêno`.

### Past tenses and ergativity
- **Intransitive** (`ameyene, şîyene, bîyene, kewtene, ronîştene...`): the subject is **direct** and the verb agrees with the subject (`ez kewta, o kewt, a kewte, ê kewtî`). `bîyene/est`: `bî (M) / bîye (F) / bîyî (PL)`. For gaining a title or a state, `bîyo`.
- **Transitive** (`kerdene, werdene, vatene, dîyene, wendene, nuştene, girewtene...`): in all past tenses (including the imperfect `-êne` and the experiential `-o`) the subject is **oblique** and the verb agrees with the object.
  - Simple (indefinite) past: M `∅` (*Mi nan werd*), F `-e` (*Mi saye werde*), PL `-î` (*Mi sayî werdî*).
  - Recent past: M `-o`, F `-a`, PL `-ê`. Remote past: `-bîyo / -bîya / -bîyê`.
- Light-verb compounds usually stay uninflected, even with a feminine or plural object: `organîze kerd, zîyaret kerd, dewam kerd, pare kerd, protesto kerd, temaşe kerd, dest pêkerd`. The subject of `dest pêkerd` and `dewam kerd` is oblique (*Bernameyî dest pêkerd*).
- In the present and subjunctive the subject is direct and a definite masculine **object** is oblique (*Ez kitabî wanena*).
- **In a single-event narrative past the `-o` participle is not used as a finite verb**: use `kerd, da, va`, not `kerdo/dayo`. `-o` is used only in the experiential recent past (`ta nika nêeşnawito`, the subject is ergative!) or inside `ame + infinitive`.

### Future and subjunctive (`do`, `wa`, `eke`, `ganî`, `eşkeno`)
- The subject is always **direct** (no ergativity). Form: `bi-` + future stem + person ending (negative `nê-`, `bi-` is dropped).
- **Subjunctive endings (decisions applied):**

| Person | Ending | Example |
|---|---|---|
| 1SG | `-a` | (no example in the source, to be verified) |
| 2SG | `-e` / `-î` | `bikere`, `bikerî` |
| 3SG | `-o` / `-a` | (no example in the source, to be verified) |
| 1PL | `-ê` or `-îme` | `bikerê` |
| 2PL | `-ê` | (no example in the source, to be verified) |

- `-î` is valid in the subjunctive (`bikerî`, `bivînî`). There is no `-î` in the imperative (`biker`, `bikere`, `meke`). There is no example of `-î` for 1SG and 3SG in the source; to be verified.
- `-îme` is used for 1PL both in the subjunctive and in the present tense (narrative).
- For "-able / future potential" use `eşkeno/ê + infinitive`. Negation with `her çiqas ... zî` takes `me-`.

### Imperative
- The direct imperative (2SG and 2PL) negation is `me-` (`meke, mê, meşo`).
- The indirect imperative (`Wa` + 3SG / 3PL) negation is `nê-` (`Wa nêro, Wa nêşêro`).

### Passive
- Synthetic: `-îyayene` (present `-îyêno / -îyeno`).
- Analytic: `yeno/yena/yenê` (present), `ame/ameye/ameyî` (past), `do bêro/bêrê` (future; `bêrê` if the shared subject is plural) + the active infinitive in `-ene`.
- `noun + bîyene` passives (`neql bîyene, weşan bîyene`) are preferred when they are attested.

### Verb-initial clause order (`[VERB] + [complement]`)
`kerde temam, kerd berz, kenê pêt, bikere şa, bîyêne bikelecan`.

### Idiom differences
`têkilî ronayene` (to establish a relationship) versus `kay bîyarê were` (to set up a game); `beşdarê X bîyene` (✗ `X de`); `behsê X kerdene`; `kefş` (to discover) ≠ `kifş` (to define/identify); `seveknayene` (to protect) ≠ `nimnayene` (to hide).

### Prefix rules
- One-syllable prefixes (`a-, de-, ra-, ro-, we-, pa-, pê-, po-, tê-, to-, ci-, ta-`) are joined before the verb.
- The negation and prohibition prefixes (`nê-, me-, bi-`) come before the prefixes (`meda`, `nêde`, `bida`).

## 3. Summary of decisions (verbs)

- Subjunctive 2SG `-e` or `-î`, 1PL `-ê` or `-îme`.
- `-î` is valid in the subjunctive; not in the imperative.
- The negative future/potential `mekerdêne`: the `me-` prefix is written plain, with no circumflex. The spelling `mêkerdêne` in the source table was wrong.
