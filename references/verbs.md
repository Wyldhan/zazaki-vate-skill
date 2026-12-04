# Fiil sistemi, ergativlik ve sözdizimi

## 1. Veritabanını kullanma

Düzensiz ve çekimli fiiller için tahmin yürütme. Tablo sorgula:

```
python3 scripts/verb_lookup.py kerdene            # lemma: tam paradigma
python3 scripts/verb_lookup.py kerd               # çekimli biçim: hangi lemma/zaman
python3 scripts/verb_lookup.py mekerdêne --slot potential_neg
```

Her fiil için 13 yuva var: `verbal_noun, past, past_neg, imperfect, imperfect_neg, potential, potential_neg, pluperfect, pluperfect_neg, present, present_neg, imperative, imperative_neg`. Bir yuvada birden fazla biçim varsa hepsi geçerli varyanttır. Hangisinin kullanılacağını bağlam belirler.

Kaynak tablo üç biçimde ayrıştırılır:
- Tek kelime lemma ile bölü (`bîyene/bîyayene`) → `bîyene` lemma, `bîyayene` alternatif lemma.
- Çok kelimeli lemma (`çarix/çarixî deştene`) bölünmez, tam dize anahtar olur.
- Aynı lemma iki satırda farklı yazımla geçerse alternatifler birleştirilir ve değişiklik `README.md` içindeki sürüm geçmişine yazılır.

## 2. Fiil kuralları

### Şimdiki / alışkanlık
- `-rd → -n-` (`ken-, wen-, ben-`), `-end → -anen-` (`wanen-`), `-a → -en-` (`bermen-`).
- Düzensizler: `ameyene → ên-/yen-`, `şîyene → şon-/şin-`, `dîyene → vînen-`, `girewtene → gen-/gên-`.
- Uçlar: `ez -a`, `ti -î (E) / -a (D)`, `o -o`, `a -a`, `ma -îme/-ê/-î` (anlatımda `-îme`, resmi yazışmada `-ê`), `şima/ê -ê/-î`.
- Olumsuz `ameyene`: `nîno / nêno`.

### Geçmiş zamanlar ve ergativlik
- **Geçişsiz** (`ameyene, şîyene, bîyene, kewtene, ronîştene...`): özne **yalın**, fiil özneye uyar (`ez kewta, o kewt, a kewte, ê kewtî`). `bîyene/est`: `bî (E) / bîye (D) / bîyî (ÇK)`. Bir unvan veya durum kazanımı için `bîyo`.
- **Geçişli** (`kerdene, werdene, vatene, dîyene, wendene, nuştene, girewtene...`): bütün geçmiş zamanlarda (kusurlu `-êne` ve deneyim `-o` dahil) özne **oblik**, fiil nesneye uyar.
  - Belirsiz geçmiş: E `∅` (*Mi nan werd*), D `-e` (*Mi saye werde*), ÇK `-î` (*Mi sayî werdî*).
  - Yakın geçmiş: E `-o`, D `-a`, ÇK `-ê`. Uzak geçmiş: `-bîyo / -bîya / -bîyê`.
- **Tek olaylı anlatı geçmişinde `-o` ortacı sonlu fiil olarak kullanılmaz**: `kerd, da, va` kullan, `kerdo/dayo` değil. `-o` yalnızca deneyim yakın geçmişinde (`ta nika nêeşnawito`, özne ergatif!) veya `ame + mastar` içinde kullanılır.

### Gelecek ve dilek kipi (`do`, `wa`, `eke`, `ganî`, `eşkeno`)
- Özne her zaman **yalın** (ergativlik yok). Biçim: `bi-` + gelecek kökü + kişi eki (olumsuz `nê-`, `bi-` düşer).
- **Dilek kipi ekleri (kararlar uygulandı):**

| Kişi | Ek | Örnek |
|---|---|---|
| 1. tekil | `-a` | (örnek kaynakta yok, doğrulanmalı) |
| 2. tekil | `-e` / `-î` | `bikere`, `bikerî` |
| 3. tekil | `-o` / `-a` | (örnek kaynakta yok, doğrulanmalı) |
| 1. çoğul | `-ê` veya `-îme` | `bikerê` |
| 2. çoğul | `-ê` | (örnek kaynakta yok, doğrulanmalı) |

- Dilek kipinde `-î` geçerlidir (`bikerî`, `bivînî`). Emir kipinde `-î` yoktur (`biker`, `bikere`, `meke`). 1. tekil ve 3. tekil için `-î` örneği kaynakta yok, doğrulanmalı.
- `-îme` 1. çoğul için hem dilek kipinde hem şimdiki zamanda (anlatı) kullanılır.
- `-able / gelecek potansiyel` anlamı için `eşkeno/ê + mastar`. `her çiqas ... zî` olumsuzluk `me-` alır.

### Emir kipi
- Doğrudan (2. tekil ve 2. çoğul) olumsuzluk `me-` (`meke, mê, meşo`).
- Dolaylı (`Wa` + 3. tekil / 3. çoğul) olumsuzluk `nê-` (`Wa nêro, Wa nêşêro`).

### Edilgen
- Sentetik: `-îyayene` (şimdiki `-îyêno / -îyeno`).
- Analitik: `yeno/yena/yenê` (şimdiki), `ame/ameye/ameyî` (geçmiş), `do bêro/bêrê` (gelecek; ortak özne çoğulsa `bêrê`) + etkin `-ene` mastar.
- `isim + bîyene` edilgenleri (`neql bîyene, weşan bîyene`) kanıtlandığında tercih edilir.

### Fiil-başta tümce düzeni (`[FİİL] + [tümleç]`)
`kerde temam, kerd berz, kenê pêt, bikere şa, bîyêne bikelecan`.

### Deyim farkları
`têkilî ronayene` (ilişki kurmak) ile `kay bîyarê were` (oyun kurmak); `beşdarê X bîyene` (✗ `X de`); `behsê X kerdene`; `kefş` (keşfetmek) ≠ `kifş` (tanımlamak); `seveknayene` (korumak) ≠ `nimnayene` (gizlemek).

### Ön ek kuralları
- Tek heceli ön ekler (`a-, de-, ra-, ro-, we-, pa-, pê-, po-, tê-, to-, ci-, ta-`) fiilden önce bitişik.
- Olumsuzluk ve yasaklama ekleri (`nê-, me-, bi-`) ön eklerden önce gelir (`meda`, `nêde`, `bida`).

## 3. Kararların özeti (fiil)

- Dilek 2. tekil `-e` veya `-î`, 1. çoğul `-ê` veya `-îme`.
- Dilek kipinde `-î` geçerli; emir kipinde yok.
- Gelecek/potansiyel olumsuzu `mekerdêne`: `me-` öneki düz yazılır, şapka yok. Kaynak tablodaki `mêkerdêne` yazımı yanlıştı.
