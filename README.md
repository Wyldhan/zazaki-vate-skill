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
| `archive/v1.0.0/` | The **Lite** edition (single `SKILL.md`, no scripts). The folder name is historical so that old links keep working; its README keeps the original MIT notice, the repository license is CC BY-SA 4.0 (see [License](#license)) |

## Which edition to use

There is one skill (version 1.4.0) in two editions with the same rules. Pick by how you use it:

| | **Lite** | **Full** |
|---|---|---|
| Files | one file: [`archive/v1.0.0/SKILL.md`](archive/v1.0.0/SKILL.md) | `SKILL.md` + `references/` + `scripts/` + `data/` |
| Setup | none: give the raw link to any chat model | copy the folder into a skills directory (needs Python 3 for the scripts) |
| Best for | quick proofreading or translation, any chat LLM, low token use | verb paradigm lookups, dictionary checks, long texts, repeatable checks |
| Dictionary, verb database, sentence checker | no | yes |

The Lite file lives in `archive/v1.0.0/` only so that links shared earlier keep working; it is kept up to date with the Full edition.

Türkçe özet: **Lite** = tek dosya, kurulum yok; ham bağlantıyı sohbet modeline ver (hızlı düzeltme ve çeviri için). **Full** = betikler, sözlük ve fiil veritabanı; fiil çekimi, uzun metin ya da tekrarlanabilir kontroller için (Python 3 gerekir). İkisi aynı sürümdür (1.4.0) ve aynı kuralları taşır.

## Usage

### Lite: raw GitHub link (any chat LLM)
Paste the raw URL of the Lite file into your prompt or system instructions:

> *"Follow the rules in `https://raw.githubusercontent.com/Wyldhan/zazaki-vate-skill/main/archive/v1.0.0/SKILL.md` to proofread / translate the text below into Kirmanckî (Zazakî) according to the Vate standard, and run the §11 audit checklist before answering."*

### Full: agent skills / IDE integration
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

**Lite: ham GitHub bağlantısı (herhangi bir sohbet modeli)**
Lite dosyasının ham URL'sini istemine ya da sistem talimatlarına yapıştır:

> *"`https://raw.githubusercontent.com/Wyldhan/zazaki-vate-skill/main/archive/v1.0.0/SKILL.md` dosyasındaki kurallara göre aşağıdaki metni Kirmanckî (Zazakî) Vate standardına uygun olarak redakte et / çevir ve yanıtlamadan önce §11 kontrol listesini uygula."*

**Full: agent skill'leri / IDE entegrasyonu**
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

- **1.4.0 (current):** New `references/writing_guide.md` (rewrite method, case and ergative slips, names, gender, Turkish→Zazaki words, forms to replace); Kurmancî table extended (`ji`, `hev-`, `serok`, `daxuyanî`, ...); `PRON-MIN` check (`mi` → `min`); all Turkish text translated to English except the README usage sections; dictionary accepts `torr`, `tahlîl`, `resm`, `silam` and others; `mezin → gird`. The Lite edition (single file) was brought to the same rules and now shares the version number.
- **1.3.0:** Sentence-level `scripts/sentence_check.py` (pronouns, ezafe stacks, postposition order, commas, Kurmancî words); Kurmancî table and `bo`, `labelê`, `la`, `ne...ne` decisions; consistency fixes across docs and data header.
- **1.2.1:** Affix-aware `word_check.py` with `dialect` status and `--summary`; updated rules in `SKILL.md` and `references/`.
- **1.0.0:** Initial release (single file). Tagged `v1.0.0`; the file now continues as the Lite edition.

## Sources & Acknowledgments

- **Primary orthographic reference:** *Rastnuştişê Kirmanckî (Zazakî)*, prepared by **Grûba Xebate ya Vateyî** (*Weşanxaneyê Vateyî*, Istanbul, 2005).
- **Special thanks:** **Deniz Gündüz**, **Mehmet Ölmez** and **Muzafer Xeylanij**.
- **Writing guide:** `references/writing_guide.md` comes from the `zazaki-nustis` skill, the working rules of a Zazaki teacher and translator collected from his corrections.
- **Data:** `.aff` and `.dic` derive from [KurdishHunspell](https://github.com/sinaahmadi/KurdishHunspell) (Veysel Yıldızhan & Sina Ahmadi).

## License

[CC BY-SA 4.0](LICENSE). Full legal text: https://creativecommons.org/licenses/by-sa/4.0/legalcode
