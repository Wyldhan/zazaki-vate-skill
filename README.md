# Zazaki (Kirmanckî) Vate Standard — Proofreading & Translation Skill (v1.4.0)

A model-agnostic skill for proofreading and translating into **Kirmanckî (Zazakî)** according to the **Vate** written standard. The main file is `SKILL.md`; `references/`, `scripts/` and `data/` are its supporting files.

## Layout

| Path | Contents |
|---|---|
| `SKILL.md` | Skill entry point (core rules) |
| `references/` | Detailed rules: orthography, morphology, verbs, syntax and translation, writing guide |
| `scripts/verb_lookup.py` | Verb lemma or inflected-form lookup (JSON output) |
| `scripts/word_check.py` | Word check against the Vate dictionary and affix file |
| `scripts/sentence_check.py` | Sentence-level check: pronouns, ezafe stacks, postposition order, commas, Kurmancî words |
| `data/` | Runtime data: verb database (`verbs.json`), Vate affix profile (`zza-Latn-v03-vate.aff`, profile `zza-Latn-v03-vate`), dictionary (`zza-Latn-v03.dic`) |
| `archive/` | Previous versions. `archive/v1.0.0/` keeps its original MIT notice; the current license is CC BY-SA 4.0 (see [License](#license)) |

## Which version to use

| Situation | Use | Why |
|---|---|---|
| Quick proofreading or translation in any chat LLM, no setup | v1.0.0 (`archive/v1.0.0/SKILL.md`) | Single file, paste the raw link, no code execution needed |
| Verb paradigm lookups (exact forms, slots) | v1.4.0 (`scripts/verb_lookup.py`) | Exact forms from the database instead of model recall |
| Checking long texts or many words | v1.4.0 (`scripts/word_check.py --summary`) | Returns compact counts and problem lists, so the full word list does not have to be loaded into context |
| Repeatable checks across documents | v1.4.0 | Same input gives the same output; results can be compared over time |
| Environments with Python 3 and skill support | v1.4.0 | Full rule set plus data and scripts (standard library only) |

Türkçe özet: Hızlı ve kurulumsuz bir düzeltme ya da çeviri için sohbet modeline v1.0.0 bağlantısını ver. Fiil çekimi, uzun metin ya da tekrarlanabilir kontroller için v1.3.0 kullan; betikler Python 3 gerektirir.

## Usage

### Option 1: Raw GitHub link (any chat LLM)
Paste the raw URL of `SKILL.md` into your prompt or system instructions:

> *"Follow the rules in `https://raw.githubusercontent.com/Wyldhan/zazaki-vate-skill/main/SKILL.md` to proofread / translate the text below into Kirmanckî (Zazakî) according to the Vate standard, and run the §6 checklist before answering."*

### Option 2: Agent skills / IDE integration
Copy this folder into your project's skills directory (e.g., `.claude/skills/`, `.agent/skills/`).

### Scripts

```
python3 scripts/verb_lookup.py kerdene
python3 scripts/verb_lookup.py kerd --slot past
python3 scripts/word_check.py kerdene bîyayene
python3 scripts/sentence_check.py --stdin --review < file.txt
echo "text" | python3 scripts/word_check.py --stdin --summary
```

### Türkçe kullanım

**Seçenek 1: Ham GitHub bağlantısı (herhangi bir sohbet modeli)**
`SKILL.md` dosyasının ham URL'sini istemine ya da sistem talimatlarına yapıştır:

> *"`https://raw.githubusercontent.com/Wyldhan/zazaki-vate-skill/main/SKILL.md` dosyasındaki kurallara göre aşağıdaki metni Kirmanckî (Zazakî) Vate standardına uygun olarak redakte et / çevir ve yanıtlamadan önce §6 kontrol listesini uygula."*

**Seçenek 2: Agent skill'leri / IDE entegrasyonu**
Bu klasörü projenin skill dizinine kopyala (ör. `.claude/skills/`, `.agent/skills/`).

**Betikler**

```
python3 scripts/verb_lookup.py kerdene
python3 scripts/verb_lookup.py kerd --slot past
python3 scripts/word_check.py kerdene bîyayene
python3 scripts/sentence_check.py --stdin --review < dosya.txt
echo "metin" | python3 scripts/word_check.py --stdin --summary
```

## Corpus test (v1.3.0)

Tested on *KKV.txt* (1,655,392 tokens, 127,477 sentences).

`scripts/word_check.py`:

| Status | Tokens | Share |
|---|---|---|
| known | 1,477,096 | 89.23% |
| unknown | 101,358 | 6.12% |
| variant | 62,799 | 3.79% |
| dialect | 14,060 | 0.85% |
| nonstandard | 79 | 0.005% |

`scripts/sentence_check.py --review` (9,633 sentences flagged):

| Level | ID | Flags | Per 1,000 sentences |
|---|---|---|---|
| warn | PUNCT-COMMA | 2,635 | 20.7 |
| warn | KURM-LEX | 574 | 4.5 |
| warn | PRON-FORM | 162 | 1.3 |
| warn | SEM-SEBAKE | 25 | 0.2 |
| review | PRON-EY | 4,386 | 34.4 |
| review | EZ-STACK | 1,013 | 7.9 |
| review | KURM-LEX | 965 | 7.6 |
| review | PRON-CI | 783 | 6.1 |
| review | ORDER-STACK | 505 | 4.0 |
| review | KURM-DI | 308 | 2.4 |
| review | ORDER-POST | 8 | 0.1 |

## Version history

- **1.4.0 (current):** New `references/writing_guide.md` (rewrite method, case and ergative slips, names, gender, Turkish→Zazaki words, forms to replace); Kurmancî table extended (`ji`, `hev-`, `serok`, `daxuyanî`, ...); `PRON-MIN` check (`mi` → `min`); all Turkish text translated to English except the README usage sections; dictionary accepts `torr`, `tahlîl`, `resm`, `silam` and others; `mezin → gird`.
- **1.3.0:** Sentence-level `scripts/sentence_check.py` (pronouns, ezafe stacks, postposition order, commas, Kurmancî words); Kurmancî table and `bo`, `labelê`, `la`, `ne...ne` decisions; consistency fixes across docs and data header.
- **1.2.1:** Affix-aware `word_check.py` with `dialect` status and `--summary`; updated rules in `SKILL.md` and `references/`.
- **1.0.1 (archive update):** `archive/v1.0.0/` now also holds the writing guide (§12) and the spelling, month, date and ordinal alignment fixes. The `v1.0.0` tag still points to the original release.
- **1.0.0 (previous):** Initial release. Archived in `archive/v1.0.0/` and tagged `v1.0.0`.

## Sources & Acknowledgments

- **Primary orthographic reference:** *Rastnuştişê Kirmanckî (Zazakî)*, prepared by **Grûba Xebate ya Vateyî** (*Weşanxaneyê Vateyî*, Istanbul, 2005).
- **Special thanks:** **Deniz Gündüz** and **Mehmet Ölmez**.
- **Writing guide:** `references/writing_guide.md` comes from the `zazaki-nustis` skill, the working rules of a Zazaki teacher and translator collected from his corrections.
- **Data:** `.aff` and `.dic` derive from [KurdishHunspell](https://github.com/sinaahmadi/KurdishHunspell) (Veysel Yıldızhan & Sina Ahmadi).

## License

[CC BY-SA 4.0](LICENSE). Full legal text: https://creativecommons.org/licenses/by-sa/4.0/legalcode
