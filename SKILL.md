---
name: zazaki-kirmancki-vate
version: "1.3.0"
description: Kirmanckî (Zazakî) yazım denetimi, dilbilgisi kontrolü ve Türkçe/İngilizce'den Zazakiye çeviri. Vate standardı (Sürüm 1) esas alınır; düzensiz ve çekimli fiiller için veritabanı ve sözlük betikleri kullanılır. Triggers on Zazaki, Kirmanckî, Zazakî, Vate standardı, Kirmanckî yazım, Zazaki çeviri, fiil çekimi.
---

# Kirmanckî (Zazakî) Vate standardı

Bu skill, Vate standardına (*ziwano nuştekî*) göre Kirmanckî metinleri denetler ve çevirir. Tek bir lehçeye göre değil, birleşik yazım standardına göre çalışır.

- **Profil:** `zza-Latn-v03-vate`. Lehçeye özgü ekler çıkarılmıştır. Kullanıcı metninde lehçe biçimi görürsen işaretle; standart karşılığı sözlükten doğrula, bilmiyorsan sor.
- **Notasyon:** `✓ doğru | ✗ yanlış`
- **Kaynaklar:** Vate *Rastnuştişê Kirmanckî* (2005), Deniz Gündüz *Dil Dersleri*, çeviri editörlüğü kuralları.

## 1. Hızlı kurallar (her yanıtta geçerli)

1. **Karakterler:** Yalnızca 31 harf. `ğ, ü, ö, İ, ı` ve apostrof (`’`) yasak. Apostrof yalnızca elisyonda ve büyük harfli kısaltma eklerinde. ✓ `Îstanbul`, `KIRMANCKÎ` ✗ `İstanbul`, `KİRMANCKİ`.
2. **`îy`:** Ek sınırında (kök sonu `i/î` + `y-` ile başlayan ek) `î` yazılır (`bîyene`, `dîyin`); `iy` yasak. Kök içi yazım sözlüğe göredir (`tiya`, `biya`, `niyo` sözlükte standarttır).
3. **Zamirler:** Sahip cümlenin yalın öznesiyse `xo`; önceki cümlenin öznesiyse `ey` (E) / `aye` (D); yalnızca yönelme için `ci`. ✗ `neyî, eyî, vê, vî, man, şiman`.
4. **Ezafe:** Sağdan sola tek blok. Değiştiren isim sıfattan önce. `X, Y û Z` listesinde yalnızca son öge çekim alır. Çoğul uyum: `-anê ... -an`.
5. **Ergativlik:** Geçişli geçmiş zamanda özne **oblik**, fiil nesneye uyar (`Mi nan werd`, `Mi saye werde`, `Mi sayî werdî`). Geçişsizde özne **yalın**.
6. **Tek olaylı geçmiş:** `kerd, da, va` kullan. `-o` ortacı sonlu fiil olarak kullanılmaz (`kerdo` ✗). `kerdo, vato, dano` sözlükte vardır; sonlu geçmiş konumunda olup olmadığı bağlama bakılarak karar verilir, betik işaretlemez.
7. **Dilek kipi:** 2. tekil `-e` veya `-î` (`bikere`, `bikerî`), 1. çoğul `-ê` veya `-îme`. Dilek kipinde `-î` vardır; **emir kipinde `-î` yok** (`biker / bikere`, `meke`).
8. **Olumsuzluk:** `nê-` (olumsuz); `me-` (yasaklama, doğrudan emir, potansiyel olumsuz). Dolaylı emir `Wa nêro`.
9. **Ekler:** Eril, dişil ve çoğul ezafe ve belirlilik için bkz. `references/morphology.md`. `-ên` yapılmış olma, `-in` içerme. `-în` **ek olarak** yasak; kök sonu `-în` sözlüktedir (`bîn, çîn, dîn, senîn`).
10. **Soyut isim:** `-îye` (`azadîye`). `-ey` soyut isim eki olarak yasak; kök sonu `-ey` sözlüktedir (`qisey, biney, serey, namey`).
11. **Üstünlük:** `tewr`. Karşılaştırma: `-êr / -yêr`. Güney lehçesinde `-êr` belirsizlik eki de olabilir (`keynekêr`).
12. **Kurmancca sızıntısı:** `bo` (fiil biçimi değilse), `şax, mijar, gelek, parastene` ve `di X de` kalıbını tespit et, standardıyla değiştir (`references/syntax_and_translation.md` §2). `labelê`, `la`, `ne...ne` ve fiil biçimindeki `bo` (`bîyene`) Kirmanckîdir; işaretleme. `bi, di, ez` Kirmanckî'de de vardır; tek başına işaretleme, yalnızca Kurmancca kalıp içinde (`bi X re`, `di X de`) bağlama bak.
13. **Virgül yasağı:** `ke, û, la, labelê, hem...hem, yan...yan, ne...ne` ve seri eylemlerin önünde ve sonunda virgül konmaz.

## 2. Hangi betiği ne zaman kullanmalısın

Büyük veri tabanlarını bağlama yükleme. Sorgu betiklerini çalıştır, yalnızca dönen sonucu kullan.

| İhtiyaç | Komut |
|---|---|
| Fiilin tam paradigması (lemma) | `python3 scripts/verb_lookup.py LEMMA` |
| Çekimli bir biçim hangi fiile ait | `python3 scripts/verb_lookup.py BIÇIM` |
| Belirli zaman yuvası | `python3 scripts/verb_lookup.py BIÇIM --slot past` |
| Sözcük sözlükte mi, standart karşılığı var mı | `python3 scripts/word_check.py SÖZCÜK` |
| Metin tümünü tara | `echo "metin" \| python3 scripts/word_check.py --stdin` |
| Uzun metin özeti | `python3 scripts/word_check.py --stdin --summary < dosya.txt` |
| Cümle bazlı kontrol (zamir, ezafe yığını, edat dizilimi, virgül, Kurmancca) | `echo "metin" \| python3 scripts/sentence_check.py --stdin` |
| Aynı kontrol, gürültülü ipuçlarıyla | `python3 scripts/sentence_check.py --stdin --review` |

- `word_check.py` her sözcüğü sözlük kökü + `.aff` önek/ek olarak çözümler (çekimli biçimler de `known` olur). Durumlar: `known` (`stem`, `affix` alanları), `variant` (standart karşılık `standard` alanında), `nonstandard` (standart yok), `dialect` (Vate profilinde olmayan lehçe eki; standart biçim `suggest` alanında, ör. `kenû` → `keno`, `bikerî` → `bikere`), `unknown`. `unknown` bir hata değil, bilinmeyen sözcüktür; düzeltme önerme, sor.
- Bayraklar kayıt bazındadır: `nê, û, de, ey` gibi hem standart hem standart dışı kaydı olan sözcükler standart bir çözümlemeleri varsa `variant` sayılmaz.
- Çıktıdaki `chars` alanı 31 harf dışı karakter (`ğ ü ö ı İ ’`) bildirir. Özel ad ve alıntıda beklenir; Kirmanckî sözcükte hata sayılır.
- Uzun metinde `--summary` kullan: durum sayıları ve en sık sorunlar gelir.
- Aynı çekimli biçim birden fazla lemmaya ait olabilir. Bağlama göre seç; belirsizse söyle.
- `sentence_check.py` yalnızca işaretler, düzeltme uydurmaz; yalnızca cümlesi döner. Varsayılan çıktı `warn` düzeyidir (yazılı kuralın yasakladığı kalıp). `--review` bağlama bakmayı gerektiren ipuçlarını da ekler (`PRON-EY`, `PRON-CI`, `EZ-STACK`, `ORDER-POST`, `ORDER-STACK`, `KURM-DI`, sözlükte de olan Kurmancca sözcük). `word_check.py` `neyî, eyî, man, şiman` gibi yasaklı zamirleri `known` sayar; bunları yakalayan `sentence_check.py`'dir.
- `sentence_check.py` ergativliği (özne yalın/oblik) denetlemez: sözlükteki geçişlilik etiketleri güvenilir değil. Bunu 6. maddedeki listeyle elle kontrol et.

## 3. Referans dosyaları

| Dosya | Ne zaman oku |
|---|---|
| `references/orthography.md` | Yazım, büyük harf, tarih, noktalama, sözcük sınırı, birleşik fiil |
| `references/morphology.md` | Ekler, zamirler, isim çekimi, ezafe, cinsiyet, sayılar, edatlar |
| `references/verbs.md` | Fiil çekimi, ergativlik, dilek ve emir kipi, edilgen, deyimler |
| `references/syntax_and_translation.md` | Çeviri stratejisi, Kurmancca sözlük, künye ve kurum terimleri |

## 4. Proofreading akışı

1. Metni cümle cümle oku. Büyük harf, tarih, kesme işareti ve virgül kurallarını kontrol et.
2. Her fiil için `verb_lookup.py` ile paradigmayı doğrula. Çekim hatası varsa doğru biçimi yuva adıyla ver.
3. Metindeki sözcükleri `word_check.py --stdin` ile kontrol et. `variant` ve `nonstandard` olanları işaretle.
4. `sentence_check.py --stdin` çalıştır. `warn` bulgularını düzelt. Ezafe ve zamir kararlarını (`xo / ey-aye / ci`, çoğul uyum, ergativlik) kendin kontrol et; betik bunların yalnızca bir kısmını yakalar. Üç veya daha fazla `-ê/-yê/-îşê` yığını varsa sonlu tümceye çevir.
5. Düzeltmeleri **yalnızca** değişen cümlelerle ver. Tüm metni yeniden yazma.

## 5. Çeviri akışı

1. Kaynak tümceyi isim-fiil yığını ve edilgen yapı açısından incele.
2. Fiilleri paradigmadan seç; ergativ özne ve nesne uyumunu sağla.
3. Ezafe, zamir ve ek kurallarını uygula.
4. Yazım ve Kurmancca denetimi için 1. adımdaki kontrol listesini çalıştır.

## 6. Çıkış öncesi kontrol listesi

1. **Karakterler:** `İ, Ü, Ö, Ğ, ı` yok mu? Özel ad veya tarihte `’` yok mu?
2. **Zamirler:** Her üçüncü kişi zamiri `xo` / `ey-aye` / `ci` ayrımına uygun mu?
3. **Ezafe:** Sağdan sola ve değiştiren sıfattan önce mi? `X, Y û Z` yalnızca son öge çekimli mi? `-anê ... -an` uyumu tam mı?
4. **Özel adlar ve cinsiyet:** `-o→-yî`, `-î→-yê`, `-a→çıplak` uygulandı mı? `kultur, edebîyat, hêz` eril; `festîval, xebat` dişil.
5. **Ergativlik:** Geçişli geçmişte özne oblik, fiil nesneye uyuyor mu? Geçişsiz ve dilek kipinde özne yalın mı?
6. **Fiiller:** Tek olaylı geçmişte `-o` ortacı yok mu? Dilek kipinde 2. tekil `-e` veya `-î`, 1. çoğul `-ê` veya `-îme`? Emir kipinde `-î` yok mu? Fiil-başta düzen (`kerd berz`)?
7. **Sözdizimi:** Üç ve daha fazla `-ê/-yê/-îşê` yığını sonlu fiille yeniden yazıldı mı? İlgi kalıplarında bağlayıcı kullanıldı mı?
8. **Kurmancca:** §2'deki sözcüklerden hiçbiri kalmadı mı (`bo` fiil değilse, `şax, mijar, gelek, parastene, di X de`)?

## 7. Kararlar (Vate standardı için)

- `asinên` ve `asinin` ikisi de doğru.
- `-êr` kuzeyde karşılaştırma eki, güneyde belirsizlik eki.
- `-dar` (sahiplik) geçerli.
- Dilek kipinde `-î` geçerli (`bikerî`, `bivînî`); emir kipinde `-î` yok. `-îme` kalır. Kural ek içindir; kök sözlükteki gibidir.
- `mekerdêne`: potansiyel olumsuz, `me-` öneki şapkasız.

Ayrıntılı karar günlüğü bu depoda yer almaz; sürüm geçmişi için `README.md` dosyasındaki Version history bölümüne bakın.
