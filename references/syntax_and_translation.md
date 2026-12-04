# Sözdizimi, çeviri stratejileri ve yasaklı sözcükler

## 1. Sözdizimi ve çeviri stratejileri

- **İsim-fiil yığınlarından kaçın.** Türkçedeki `-me/-ma/-iş/-dığı` isim yığınlarını sonlu tümcelere çevir; `ke / û / seba ke` ile bağla. Üç ve daha fazla art arda `-ê/-yê/-îşê` ismi olan tümceyi yeniden yaz. (Dar istisna: kısa amaç tümcesi `seba wereardişê X`.)
- **Kalıplar:** `îmkan dano ke...`, `ma pê şa benê ke [sonlu tümce]`, `hetê X (ra)` (edilgen fail), `X reyde ... hempar`, `derheqê X de`, `serê de pêro`, `ca nêdîyeno`, `X reyde têhet de bîyene`.
- **Tümce yerleşimi:**
  - Zincirlenmiş amaç tümcelerinin başında `seba ke` yalnızca bir kez.
  - Ağır kurumsal hiyerarşiler, iç içe `ke` zinciri yerine parantez içi tümceye (`nê X ...`) alınır.
  - İlgi belirleyicileri (`yo/ya ke...`) baş isimden hemen sonra gelir, tümce sonuna bırakılmaz.
- **Masal kalıpları:** "Bir varmış bir yokmuş" = `Beno, nêbeno…`; kapanışta "burada" = `tîya de` (`nîka de` zamansaldır).
- **Ses taklidi:** Zazaki fiil/isim kökünden türet (`çilk, çilk` ← `çilkayene`; `çirr, çirr` ← `çirre`). Türkçe ses sözcüğünü aktarma.

## 2. Kurmancca girişimi (✗ → ✓ Kirmanckî)

Kurmancca sözcük sızıntısı tespit edildiğinde standart karşılığı öner.

| ✗ Kurmancca | ✓ Kirmanckî |
|---|---|
| `bo` | `seba` |
| `pêşeroj` | `demo ameyox` |
| `şax` | `beş` |
| `mezin` | `pîl` |
| `pirtûk` | `kitab` |
| `werzîş` | `spor` |
| `hebîyene` | `est bîyene` |
| `veguhastiş` | `res` |
| `lêkolîn` | `cigêrayîş` |
| `vê / vî` | `nê` |
| `guhdarî` | `goşdarî` |
| `tışt` | `çî` |
| `dîsa` | `reyna` |
| `engust` | `bêçik` |
| `nêrî / nihêrîn` | `ewnîyayene` |
| `lê` (bağlaç) | `la` |
| `di X de` | `X de` |
| `li tenişt` | `hetê X de` |
| `mijar` | `babet` |
| `cejn` | `roşan` |
| `nav` | `name` |
| `raz` | `sir` |
| `xamoşî` | `bêvengî` |
| `gelek` | `zaf` |
| `parastene` | `pawitene` |
| `rûniştene` | `ronîştene` |
| `bêheqî` | `bêpereyî` |
| `hevpar / hevbeş` | `hempar` |
| `pîşeyî` | `meslegî` (`meslegdaran`) |

Kirmanckî olarak onaylananlar (işaretleme): `labelê`, `la`, `ne...ne` ve fiil biçimindeki `bo` (`bîyene` dilek kipi, ör. `ro şima bo`). `bo` yalnızca edat olarak (Kurmancca "için") sızıntıdır.

## 3. Kurumsal ve künye terimleri

- Belediye ve hukuk: `Şaredarîya Şaristanê Pîlî ya [Şehir]`, `Serokê Şaredarîye / Hemşaredar, -e`, `Serekîya Dayîreyê ...` (`Komelkî, Weşîye, Çapemenîye`), `Mudirîya Beşê ...`, `Hetkarê Sekreterê Pêroyî`, `Merkezê Fuar û Kongreyan ê ...`, `gede` (`gedeyî`), `zarokîstan`, `asayîş / emnîyetî de hîs kerdene`, `rewşa acîlan`, `neweşxane`, `haydarkerdiş` (bildirim), `agahdarkerdiş` (açıklama), `doneyê şexsî`, `xo qeyd kerdene`, `serepirodayîş` (`muracat`).
- Künye: `Nuştox`, `Açarnayox`, `Îdarekarê Weşanî yê Pêroyî` (✗ `Serokedîtor`), `Nîgarkêş`, `Redaksîyon`, `Amadekerdoxê Weşanî`, `Weşanayox`, `Numreyê Sertîfîkaya Weşanayoxî`, `Cayê Weşanî`, `Mudirîya [INST] ya Pêroyî`, `Çapa Yewine / Dîyine`, `Adetê Çapî`, `Pêro heqê xo parastî yê.`, `Bê destûra nuştekî ya weşanayoxî, qet beşêkê nê kitabî nêeşkeno bêro vêşîkerdene, vilakerdene û weşanayene.`

## 4. Cümle bazlı kontrol (`scripts/sentence_check.py`)

| Kimlik | Düzey | Yakaladığı kalıp | Kural kaynağı |
|---|---|---|---|
| `PRON-FORM` | warn | `neyî, eyî, vê, vî, man, şiman` | SKILL §1.3 |
| `ORDER-POST` | review | tümce başında `ra, rê, der, reyde` | morphology §4 |
| `ORDER-STACK` | review | `bi ... ra`, `seba ... rê` (en çok iki sözcük arayla) | morphology §4 |
| `EZ-STACK` | review | art arda üç veya daha fazla `-ê` isim (başlıkta serbest) | §1 |
| `SEM-SEBAKE` | warn | bir tümcede iki kez `seba ke` | §1 |
| `PUNCT-COMMA` | warn | `ke, û, la, labelê, ge, hem, yan, ne` yanında virgül | SKILL §1.13 |
| `KURM-LEX` | warn / review | §2 tablosundaki tek sözcüklü Kurmancca girdiler (tablo çalışma anında bu dosyadan okunur); sözlükte de varsa review | §2 |
| `KURM-DI` | review | `di X de`, `bi X re` | SKILL §1.12 |
| `PRON-EY` | review | ezafe başından hemen sonra `ey/aye` | morphology §2 |
| `PRON-CI` | review | ezafe başından hemen sonra `ci` (`rê` yoksa) | morphology §2 |

Sınırlılıklar (veriyle doğrulanmıştır):

- `neyî, eyî, man, şiman` sözlükte `known` döner (`man` zamir, `şiman` ek çözümlemesiyle fiil kökü). Yasak listesi yalnızca betikte durur.
- `vê` için sözlük `al:bi` önerir; zamir bağlamında kural karşılığı `nê`'dir. `PRON-FORM` kural karşılığını verir.
- `di` sözlükte sayıdır (`po:num`, `2`). `di X de` yalnızca sayı olmadığında Kurmancca kalıptır; betik ayırt edemez, bu yüzden review düzeyindedir.
- `PRON-EY` ve `PRON-CI` aynı cümledeki öznenin kim olduğunu bilmez. Kuralın kanonik ✓ örneği (`Defterêko qijek tunika aye de bî`) bile `PRON-EY` ipucu üretir. Bu ipucu karar değil, kontrol çağrısıdır.
- Ergativlik denetlenmez. Sözlük etiketleri bunun için güvenilir değil: `nan` (ekmek) geçişli geçmiş kökü olarak etiketli, `şîya` ve `ameye` hem geçişli hem geçişsiz görünüyor, `werd`/`kerd` aynı zamanda isim. Geçişlilik için kaynak çalışma kitabından küratörlü bir liste gerekir.
- Eril baş isimde `-e → -eyê`, dişil baş isimde `-e` düşmesi (morphology §3, madde 2) ile sözcüksel `-e → -a/-eya` istisnaları (madde 7) birbiriyle etkileşir. Madde 7'deki istisna listesi kapalı değildir; bu yüzden ezafe biçimi sözlükten otomatik denetlenmez.
- `mi` / `min` (ünlüden önce) kuralının kapsamı kaynakta belirtilmemiş (özne mi, sahip mi). Betik bu kuralı denetlemez.

KKV.txt derlemi (127.477 cümle, `--review` açık) üzerindeki oranlar, 1.000 cümlede:

| Düzey | Kimlik | Oran |
|---|---|---|
| warn | `PUNCT-COMMA` | 20,7 |
| warn | `PRON-FORM` | 1,3 |
| warn | `SEM-SEBAKE` | 0,2 |
| warn | `KURM-LEX` (sözlükte olmayan) | 0,1 |
| review | `KURM-LEX` (sözlükte da olan) | 13,7 |
| review | `PRON-EY` | 34,4 |
| review | `EZ-STACK` | 7,9 |
| review | `PRON-CI` | 6,1 |
| review | `ORDER-STACK` | 4,0 |
| review | `KURM-DI` | 2,4 |
| review | `ORDER-POST` | 0,1 |

Bu oranlar doğru uyarı oranı değildir; derlem altın standart değildir (Kurmancca ve lehçe cümleler içerir). Derlemden öğrenilen ve kuralları değiştiren bulgular:

- `ORDER-POST` ve `ORDER-STACK` önce `warn` idi. Derlemde `ra`/`rê` tümce başında çoğunlukla isimdir (`Ra û rêçe`, `Rê şîo`) veya ikilemedir (`Ra - ray`); `bi xo ra`, `bi mi ra`, `seba ma rê` gibi kalıplar çok yaygındır. Bu yüzden ikisi review oldu ve `der` (isim: `Der û cîran`) listeden çıkarıldı.
- `EZ-STACK`: üç `-ê` isim zinciri yerli metinde de sık (`tayê dewanê Licê`). Çeviri stratejisi kuralıdır; yazılmış Kirmanckîyi hata saymaz. `lê lê lê lê` gibi tekrarlar ve iki harfli işlev sözcükleri (`pê, rê, lê`) sayılmaz.
- `PRON-CI` ve `PRON-EY`: önceki sözcük fiil biçimi (`da ci`, `dana ci`) veya edat (`ra ci`) ise susar.
- `bo` sözlükte fiil çözümlemesi de taşır (`be` + `-o`). Edat olarak her zaman bir tümleç alır; bu yüzden tümce sonunda veya noktalamadan önce duran `bo` fiil sayılır ve işaretlenmez. Diğer konumlarda `KURM-LEX` review verir.
- `labelê`, `la` ve `ne...ne` Kirmanckî olarak onaylandı; §2 tablosunda yalnızca `lê` kaldı.
