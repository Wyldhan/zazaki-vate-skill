# Regional forms (ağızlar) → Vate standard

Purpose: recognise regional forms when reading or proofreading texts (especially older Vate issues, folklore and poems), and give the standard form. **The standard always wins in our own writing.** A regional form is never "wrong" in a quoted folk text, a poem or a transcription of speech; flag it only when the text is meant to be in the standard.

## Source order

See `SKILL.md` §3 ("Source order"). Regional forms are recognised, not adopted: the standard always wins in our own writing. Other Vate magazine articles and the VAC corpus are sources for usage and regional forms only; older issues (1990s–2000s) may predate later standard decisions and can mix Kurmancî and Kirmanckî, so never derive a standard rule from them alone.

## How to add entries

- Copy the regional form exactly as printed, name the article, issue and region.
- Verify the standard form with `word_check.py` / `verb_lookup.py` before writing it here. Automated page summaries are unreliable (glosses and "dialect" labels were wrong in several pilot items), so only add a pair after checking it.
- If the article itself footnotes the variant, say so — that is the strongest evidence.

## Entries

| Regional form | Standard | Region / source | Note |
|---|---|---|---|
| `-ûn` (plural oblique): `çimûn` | `-an`: `çiman` | Northern (Dêrsim area); poem *Embazûnî Mi Rî* (Xecê, 1992) | `word_check.py` marks `çimûn` as dialect → `çiman`; also in `morphology.md` (`-ûn, -on, -û, -o` → `-an`) |
| `-ûnî` (plural ezafe): `embazûnî`, `çimûnî` | `-anê`: `embazanê`, `çimanê` | Same poem | The title in standard spelling would be *Embazanê Mi Rê* |
| `rî` (dative postposition, "for/to") | `rê` | Same poem (title) | `rî` is also a separate dictionary word (face), so only flag it in the postposition slot |
| `cîe` | `cê` | Palî; *Dormeyê Palî Ra Çend Îdyomî* (Xezala Şarikî, Vate 22, 2004), footnote 6 | Variant given in the article's own footnote |
| `nîe` | `nê` | Same article | Variant given in the article |
| `şehri` | `şarî` | Same article, footnote 16 | `word_check.py` also flags `şehri` as dialect |
| `dada` | `dayê` | Same article, footnote 12 | `dada` exists in the dictionary as an analysable form; in the meaning "mother" use `dayê` |
| `warzîn` | per article footnote 2: `hurzenê` | Same article | `hurzenê` not found by `word_check.py`; the dictionary suggests `warzene` for the stem. **Unresolved — check the dictionary before using.** |
| `şono` (goes) | `şino` | Gimgim; *Budalayê Gimgimî* (Akman Gedîk) | Present stem of `şîyayene` is `şin-` |
| `kuwno` (falls/enters) | `keweno` | Same story | Present stem of `kewtene` is `kewen-` |
| `nêzanîme`, `bizanîme` | `nêzanenê`, `bizanê` | Same story | Contracted stem + `-îme`; our preference for 1PL is `-ê` (see `SKILL.md` §7) |
| `budelayî` | `budalayî` (pl. of `budalaye`) | Same story | |

### Checked and found standard (do not flag)

- `mirena` (I die / would die): present stem of `merdene` is `miren-`, so `mirena` is standard. A page summary wrongly listed it as dialectal.

## Pilot scan log

- 2026-12-12: pilot over four articles (Embazûnî Mi Rî; Dormeyê Palî Ra Çend Îdyomî; Folklorê Dêrsimî De Çend Heywanan Ser O; Budalayê Gimgimî). The Dêrsim folklore article yielded no verified pairs yet (summary output unreliable; needs a manual pass).
