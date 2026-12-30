# Writing, translating and editing Zazakî (writing guide)

> Source: the `zazaki-nustis` skill (working rules of a Zazaki teacher and translator, collected from his corrections to hundreds of texts). Where this guide differs from other files in `references/`, this guide wins, because it holds the latest corrections. The checkers (`word_check.py`, `sentence_check.py`) do not cover most of these rules; apply them by hand.

This file holds the working rules of a Zazaki teacher and translator who follows the Vate Working Group standard (Grûba Xebate ya Vateyî). The rules were collected from his corrections to hundreds of texts. Where two forms compete, the form given here is the one he settled on.

Use it whenever you write Zazaki: translation from Turkish, Kurmanji or English, original writing, shortening, or checking someone's text.

## 1. The method: do not translate, write it again

The rule in his words: "Meaçarne, newe ra binuse." Word-for-word translation carries the source language's sentence structure into Zazaki, and the reader sees at once that a machine did it. Work like this instead:

1. Read the whole source and work out what it says: who did what, where, when, why, with which numbers.
2. Put the source aside and write that content as a Zazaki writer would tell it.
3. Compare with the source only for facts: every number, name, date and quotation must still be there and still be right.

What changes when you rewrite:

- **Main clause first, details after.** Write the complete main clause with its verb, then attach the detail with "ke". Never bury a long relative clause between object and verb.
  - Not: *Keyeyanê ke dewe de ciwîyenê û tengîya awe ancenê reyde qisey kerd.*
  - But: *Keyeyan reyde qisey kerd ke dewe de ciwîyenê û tengîya awe ancenê.*
- **Short sentences.** One Turkish sentence with three participles becomes two or three Zazaki sentences.
  - Source: "Dernek, çocukların sosyal gelişimini desteklemek amacıyla ücretsiz kurs açtı."
  - Literal: *Komele bi amancê piştîdayîşê averşîyayîşê gedeyan ê sosyalî kursêko bêpere akerd.*
  - Rewritten: *Komele seba gedeyan kursêko bêpere akerd. Hedef no yo ke gedeyî hetê sosyalî ra aver şêrê.*
- **A finite verb instead of a verbal noun.** *Ma dewam kenê ke torra xo xurt bikerê*, not *Ma xurtkerdişê torra xo dewam kenê*.
- **Place or topic first instead of a long izafe chain.** *Cayanê karan de ke nan pewjîyeno, şertê pakîye ameyî kontrolkerdiş*, not a chain of five linked nouns.
- **Drop source filler.** "kapsamında", "gerçekleştirildi", "toplam", "-e yönelik", "söz konusu" have no place in the Zazaki text. Say the thing itself.
- **Plain verbs.** "katkı sunmak" is *piştî dayîş*, not *piştîdayîşanê muhîman pêşkêş kerdiş*.
- **Register stays.** News stays news (no addressing the reader, no question headings, no childish tone). A poster stays short. A story may be warm. Simple and clear does not mean childish.
- **Headline and lead** may be simplified when the user owns the text. In texts from other publishers keep headline and lead as they are.
- **Shortening** ("kilm bike"): keep every speaker and every key figure, cut repetition and decorative adjectives.

Quotations: keep the meaning and the speaker's order of ideas, write natural Zazaki, do not add anything.

## 2. Working with the user

- Deliver the text alone. No notes, explanations or alternatives after it unless asked.
- Mark in **bold** every word you are unsure of, every word you coined yourself and every word with a Turkish root. The user checks the bold words first. European loanwords with no Zazaki equivalent (ergonomîk, emîsyon) need no bold.
- When the user corrects a text, the correction is a rule from then on. Acknowledge it in two lines, do not resend the whole text, and apply it in every later text. If memory is available, save it.
- The latest correction wins over older texts and over this file.
- Never defend a form with "Kurmanji has it". Kurmanji is the main source of mistakes (section 9).
- When you do not know a word: look it up in the Vate dictionary at `https://ferheng.vate.com.tr/kelime/{Turkish word}`. If it is not there, build it with Zazaki suffixes (-geh, -xane, -wan, -kar, -ox, -ij, -dar, -îye, -ên) instead of borrowing a ready Turkish or Arabic form, and put it in bold.
- When you cannot verify a sentence in another language or dialect (Hewramî, Soranî), say so. Do not guess in a text that will be published.
- In a long session re-read these rules before each new text. Most repeated mistakes come from working out of memory.

## 3. Orthography

- Alphabet: a b c ç d e ê f g h i î j k l m n o p q r s ş t u û v w x y z. Circumflex vowels **ê î û** are separate letters and never optional.
- No Turkish letters in any word, including names: ü→u, ö→o, ğ→g, ı→i, and Turkish i→î (Göktaş→Goktaş, Demir→Demîr, Sayın→Sayin, Yağız→Yagiz).
- **"ji" does not exist in Zazaki.** Use *ra* (*dewe ra*), *…an ra yew*.
- Lowercase: language names (kurdkî, tirkî, îngilîzkî, zazakî), ethnonyms (kurd, tirk), demonyms in -ij (amedij, çewlîgij), days, months, seasons, directions used as directions, religions, generic titles.
- Capital: place and country names, institutions, a title inside a name (Şêx Seîd), a direction inside a place name (Kurdîstanê Vakurî).
- Written joined: herkes, peyserşîyayîş, canêardiş, destpêkerdiş, rokerdiş, rakerdiş, pîyaciwîyayîş, bixeyr. Written apart: est o / est a / est ê, aver şino, ser keweno, pare kerd, dest pêkerd (as finite verb), pê bivînê.
- Compound verbs: apart as a finite verb (*pak kerd*), joined as a verbal noun or in the passive (*pakkerdiş, ame pakkerdiş*).
- Negation goes inside a compound noun: *canêardiş*, *feknêverdayîş*.
- Spellings to keep: torr (network), huşk, hêriş, heskerdiş, dişmenî, zerar, girêdayîş, tatbîq, îzah, tahlîl, qaînat, helbet, teqawud, sebeb, taleb, dezgeh, cehîz, viraşte, bawerbîyaye, biserûber, resm, nesl, şekl, îklîm (with k), metrekare, masa, Iraq (no circumflex), Îran, Ankara, Îstanbul.
- Numbers: 2 hezar û 500; 4 hezar û 381; 1 mîlyar. Ordinals: verên, dîyin, hîrêyin, çarin, pancin; with a figure "16." or "ê 16.". Nine is **new**.
- Dates: 5ê çeleyî 2026î, 27ê sibate, 1ê êlule de. Weekday in the oblique: roja yewşemeyî, roja îneyî.
- Months (lowercase): çele, sibate, adare, nîsane, gulane, hezîrane, temmuze, tebaxe, êlule, teşrîna verêne, teşrîna peyêne, kanûne.
- Days: dişeme, sêşeme, çarşeme, pancşeme, îne, şeme, yewşeme.

## 4. Punctuation

- **No comma where a conjunction stands**: not before û, la, çunke, ke, eke, wexto ke, badê ke, heta ke, and not after the subordinate clause either. *Eke varan bivaro ma nêşinê.*
- One comma stays: the one that closes a relative ke-clause before the main verb. *Kerrayê ke kewtbî awe, wedartî.*
- Quotation marks “…”. No em dashes. No colons to introduce every list.
- "because" is **çunke**. "also / moreover" is **sewbîna**.

## 5. Grammar that goes wrong most often

### Case

- Plural oblique is **-an**: şarê kurdan, taxanê dewan, bi desan, bi serran.
- Masculine oblique -î; after a vowel -yî: Hesenî, Alîyî, Bakirogluyî, îneyî. Feminine nouns do not change.
- A noun takes the oblique before a postposition: **mektebî de, komelî de, raporî de, kursî de, rayîrî ser o, wextî mîyan de, şaristanî de**. This is the most frequent slip. Check every "de, ra, rê, reyde, ser o".
- "verê" and "heta" also take the oblique: verê serrneweyî, heta peynîye.
- A numeral or "çend" + noun before *ra*: çend rojan ra ver, di aşman ra dima, 30î ra zêdeyêr, 17 hezarî ra zêde.
- In a coordination only the **last** item is inflected: *gede û ciwanan*, *mîyanê ciwan û komelî de*, *seba gede û pîlan*.
- Say "one of": **X-an ra yew o**. Never *yew ê X-an o*.
- "after this": **naye ra dima / naye ra pey**. Never *na ra dima*.
- "on the one hand … on the other": **hetêk ra … heto bîn ra**.

### Ergative (past tenses of transitive verbs only)

- The agent is oblique, the object direct: *Hesenî nan werd. Ey kitabî wendî. Mi a dîye.*
- Also in the imperfect: *Ey şarê xo ra hes kerdêne.*
- Inanimate agents too: *Qerarî tesîr kerdo.*
- In the present and subjunctive the subject is direct and the **object** oblique: *Ez kitabî wanena. Gilanê şikiteyan pak kenê.*
- The verb agrees with the object: *agahî girewte, piştî daye, bale ante, salatayî werdî.*
- Light-verb compounds usually stay uninflected: *organîze kerd, zîyaret kerd, dewam kerd, pare kerd, protesto kerd, temaşe kerd, dest pêkerd* even with a feminine or plural object.
- Intransitive verbs take a direct subject and agree with it: **ewnîyayene, persayene, ameyene, şîyene, vejîyayene, xebitîyayene, musayene**. *Azad persa. Gedeyî ewnîyayî. A ameye. Ez musaya.*
- The subject of *dest pêkerd* and *dewam kerd* is oblique: *Bernameyî dest pêkerd. Çalakîyan dewam kerd.*

### Izafe

- Possession: masculine **-ê**, feminine **-a**, plural **-ê**; oblique plural **-anê**: keyeyê Hesenî, kênaya mi, kitabê wendekaran, kitabanê wendekaran.
- Noun + adjective takes **-o / -a / -ê** with a bare adjective: perwerdeyo teorîk, cuya newîye, sîyaseto demokratîk, daro berz.
- In the oblique the adjective is inflected too: demê neweyî, tehqîqatê neweyî, dîkê sûrî, dîkanê sûran, problemanê sîyasîyan.
- Order: head + possessor + linker + adjective: *îradeyê şarî yo sîyasî, lajê min o şenik, wezîfeyê ciwanîye yo bingeyin*.
- Linker after a consonant is written apart as **ê / a / o**; after a vowel **yê / ya / yo**: *Meclîsê Cinîyan ê Amedî, perwerdeyê xo yê newe*.
- Indefinite: **-êk** alone (dayîkêk, cinîyêk); **-êko / -êka** before an adjective (kursêko bêpere, cuyêka azade); **-êkê** before a possessor or complement (ziwanêkê bêdewlet).
- A predicate adjective after an indefinite noun stays bare: *gamêka muhîm a*.
- No "ê" before "ke" after a plural oblique izafe: *projeyanê golekan ke …*.
- A definite noun before "ke" takes -o / -a / -ê: *rayîro ke, çimeyo ke, aya ke, êyê ke*.

### Copula and the final -e

- A feminine word in -e drops the -e directly before the copula: *na say a, cuya demokratîk a, taxa dew a, a kênek a*. Also at the end of an izafe: *ameyoxê herêm o*.
- A feminine word followed by "û" takes no -e: *cuyêka azad û komunale*.
- Copula agrees with the subject: *o … o, a … a, ê … ê*; 1st person *ez … a*.
- A measure before the copula stays bare: *5 mîlyon ton o*.

### Relative clauses

- The head noun takes its case from the verb **inside** the relative clause: *Kesanê ke waşt …* (past transitive there, so oblique); *Tesîsê ke xebitîyenê, înan rê …* (intransitive there, so direct, then a resumptive pronoun).
- After a long relative clause use a resumptive word: **tede, tira, ci ser o, înan rê**.

### Postpositions: the absolute rule

- **A postposition never follows a verb.** It follows its noun, and "ke" follows the postposition: *heme dewan de ke tengîya awe ancenê, …* Never *dewanê ke tengîya awe ancenê de*.
- Check every sentence for a verb directly followed by de / ra / rê / reyde / ser o before you send it.
- Patterns: derheqê X de; X ser o (not *serê X*); bale ante X ser o; binê X de; dormeyê X de; kişta X de; vera X; X reyde (no "bi"); bi rayîrê X (by means of); bi X (with, oblique); pê X (instrument: pê goga xo, pê daran); seba X; bê X (oblique); X ra ver, X ra pey; mabênê X de.
- *X rê veng dayîş / venga X dayîş*; *X ra vatiş* (say to); *X rê cewab dayîş*; *X ra bawer kerdiş*; *X reyde têkilî ronayîş*; *X ra fek verdayîş*; *zerar dayîş X*.

### Verbs

- Verbal noun and passive: **-iş** (plankerdiş, ame kerdiş, yeno viraştiş, do bêro dayîş, ameyî kerdiş). The -ene infinitive also exists in the standard and some publishers prefer it in passives. Use one form through a text; if the user has a house style, follow it.
- Passive stems: bidîyo, biancîyo, dîyaye; passive of dîyene is *dîyayîş*.
- Negative passive subjunctive: **nêro / nêrê** (never *nêbêrê*). bi- and nê- never stand together: bikero / nêkero.
- Prefixed verbs take no bi-: akero, rono, dekero, rakewo, rokero.
- Future: do + subjunctive (*do bêro, do bikerê*). Feminine subject: *do bikera, biewnîya*.
- Pluperfect -bî is invariant (*werdbî, vejîyaybî, qedênabî*). Imperfect -êne is invariant.
- Evidential: -o / -a / -ê (*ameyo, kerda*).
- ganî + subjunctive; the subject stays direct.
- "wa" only for third-person wishes. In first-person plural headlines write *Ma … bikerê* without "wa".
- Imperative negative with me-: meke, meşo.
- Feminine past of ameyene is *ameye*; feminine participle -a: *haştîya menda, seserra vîyarta*.
- "eşkeno" and "şêno" are both correct.
- Comparative **-êr** (dergêr, zêdeyêr, kêmîyêr, nêzdîyêr), superlative **tewr**.

## 6. Names

- Feminine given names ending in a consonant take **-e**: Zîlane, Berîvane, Zeynepe, Pervîne. Names ending in a vowel do not change: Roşna, Derya, Neşe.
- Full name: given name (with -e) + bare surname. Whether a woman's surname used alone takes -e (*Tuncele vat*) is a house-style choice; ask the user, and until then leave Turkish official names bare.
- Masculine names take -î / -yî as agent of a past transitive verb and before postpositions, also after a title: *Serhat Erenî vat, Ayî vat, Hesoyî, Chaplînî*.
- A title before a name stays uninflected: *mamosta Henane, fermandar Dîlane*.
- Foreign names in Latin script keep their spelling (René Descartes, William Shakespeare); names from other scripts follow pronunciation (Gorbaçov).
- Acronyms inflect with an apostrophe: *UNESCO'yî, NATO'yî*.
- Places: Amed (Diyarbakır), Wan, Mardîn, Riha (Urfa), Xarpêt (Elazığ), Çewlîg (Bingöl), Dêrsim (Tunceli), Êlih (Batman), Colemêrg (Hakkâri), Şirnex, Agirî, Erzirom, Sêwregi, Pîran (Dicle), Gêl (Eğil), Hêni (Hani), Licê, Farqîn (Silvan), Çêrmûge (Çermik), Erxenî (Ergani), Pali, Xozat, Nisêbîn, Qoser (Kızıltepe), Şingal, Qamişlo, Silêmanîye, Hewlêr, Swîsre, Yûnanîstan, Almanya, Amerîka. North Kurdistan is **Vakur**, the oblique of Rojawa is **Rojawanî**.
- Kurmanji as a language name: *kirdaskî (kurmancî)*.

## 7. Noun gender

`†` marks a word that is not in the local dictionary (checked 2026-12-29): verify it at ferheng.vate.com.tr before use, otherwise put it in bold. The gender tags in the local `.dic` are not always reliable (it tags `ders` and `festîval` masculine; the online Vate dictionary gives `derse` and `festîvale`, feminine).

Check the Vate dictionary: (n) = nêrî, (m) = makî. Words settled by correction:

- **Masculine:** perwerde, têkoşîn, îrade, wezîfe, hedef, dem, wext, hewte, rapor, proses, konferans, panel, tûrnuva†, problem, pêşnîyaz, firsend, qanûn, meclîs, rejîm, şoriş, sîyaset, komel (society), komun†, heyet, cemîyet, federasyon, însîyatîf, form, slogan, tarîx, mîras, nasname, edalet, huqûq, zulm, şîdet, nefret, eleqe, tecrube, hal, gaz, erdlerz, muebbet†, depo, camî, goristan, kuçe, cade, bulwar, rojname, weşan, menu†, muzîk, kok, pêl, hêlîn, xele, çok, kitabxane, hepisxane, şaristan, krîz, ajans, vatiş, vate, beyanat, tatbîqat†, prêmîyer†, dewr, serebûd†, statu, çele, Îran, Iraq†.
- **Feminine:** dewlete, komele (association), rêxistin†, komîte, festîval, park, salone, muze, otobuse, girawe, qesr, dosya, cenaze, beyraqe, adres, artêş†, komar†, nobete, mume, şîîr, kovare, grûbe, herême, game, roje, aşme, seserre, serrgêr†, pers, babete, bale, mana, merhele, munaqeşe, ekonomî, çapemenî†, hişyarî, çalakî, eşkerayî, rewşe, kede, xebere, hûmare, ders, dore, xete, goge, pencera, ling, çeku, quleya awe, kengula, komxebate, hewceyî†, mêmandarî, tablo.

## 8. Words: Turkish → Zazaki

- **People and society:** çocuk gede · genç ciwan, gençlik ciwanîye · kadın cinî · erkek camêrd · insan merdim · halk şar · yurttaş hemwelatî · kardeş(ler) wayûbira† · atalarımız kalûpîranê† ma · engelli astengdar · gönüllü zerrîwaz · bilim insanı zanyar · aydın roşnvîr · çalışan xebatkar · sporcu sporkar · oyuncu kaybaz · yönetmen rejîsor · seyirci temaşekerdox · öğrenci wendekar · öğretmen mamosta · büyükelçi sersefîr · avukat avûkat · doktor doktor.
- **Institutions:** dernek komele · toplum komel · örgüt rêxistin† · kurum dezgeh · birim yewîne · kurul heyet · birlik yewîye · devlet dewlete · hükümet hukmat · meclis meclîs · başkan serek · eş başkan hemserek · yardımcı hetkar · kurucu ronayox · sözcü vatox · bağımsız xoser · yerel herêmkî† · kamu pêroyî, kamuoyu raya pêroyî · anayasa Qanûnê Esasî · hastane nêweşxane · okul mekteb / dibistan† · yemekhane aşxane · mezarlık goristan · sergi nawitgeh · sahne sehne.
- **Abstract:** destek piştîdayîş (piştî dayîş) · dayanışma piştîpêdayîş† · iş birliği hemkarî · ortak hempar · eşit seypê, eşitlik seypêyî · barış aştî (haştî) · özgürlük azadî · mücadele têkoşîn · direniş xoverdayîş · irade îrade · kararlılık qerardarî · tutum hal û tepş · denge hemsengî† · sorun problem · çözüm çareserî · gündem rojeve · açıklama beyanat / eşkerayî · çağrı vengdayîş · talep waştiş / taleb† · öneri pêşnîyaz · şikâyet gazin · gözlem çimdarî† · inceleme etud · denetim kontrol · içerik tedeyî · terim term · örnek nimûne · somut berçim† / şênber · sürdürülebilir domdar · olağanüstü awarte · geleneksel tradîsyonî · köklü kokdar · kapsamlı hîra · güvenli biemnîyet†, güvenlik emnîyet · önleyici vernîgirewtox† · kalıcı menda · karamsar bêhêvî · onurlu birûmet · gururlu sereberz · vahşi hovane† · zayıf qels.
- **Actions:** kullanmak xebitnayîş · tanıtmak daşinasnayîş · geliştirmek aver berdiş · gelişmek aver şîyayîş · gerçekleştirmek ca ardiş · düzenlemek organîze kerdiş · yürütmek rayraberdiş† · sürdürmek dewam kerdiş · başlamak dest pêkerdiş · bir araya gelmek ameyene têhet / pêser · görüşmek têkilî ronayîş · iletişime geçmek têkilî ronayîş · dile getirmek ardiş ziwan / vatiş · dikkat çekmek bale antiş X ser o · önem vermek muhîmîye dayîş · saygı göstermek hurmet kerdiş · anmak yad kerdiş · korumak pawitiş · yaşatmak gandar kerdiş · ulaştırmak resnayîş · birbirine bağlamak pê resnayîş · kaldırmak / gidermek hewanayîş · yıkmak rijnayîş · kazmak kendiş · ekmek ramitiş · dikmek ronayîş · ölçmek peymawitiş · değişmek bedilîyayîş, değiştirmek bedilnayîş · kirletmek lêmin kerdiş · kurumak ziwa bîyayîş · yetmemek qîm nêkerdiş / bes nêkerdiş · ertelemek taloq kerdiş · vazgeçmek fek verdayîş · uzlaşmak pê kerdiş · yenmek bin vistiş · kazanmak dest vistiş · uyanmak haya bîyayîş · binmek wenîştiş · öğrenmek musayîş / bander bîyayîş · yaşamını yitirmek cuya xo ra bîyayîş · müdahale etmek mudaxeleyê X kerdiş · gözaltına almak destbend† kerdiş · tutuklamak tepîştiş.
- **Things and nature:** su awe · içme suyu awa şimitişî · atık su awa lêmine · yağmur varan · kar vewre · sel laser · deprem erdlerz · yangın şewat · çevre cugeh · ada girawe · orman daristan · ağaç dare · çalı lem · meyve fêkî · sebze sewze · çiçek vilike · kök rîç · kuyu bîr · baraj awbend · boru borî · musluk çeşme · yol rayîr · kaldırım peyarayîr · kavşak çatrayîr · köprü pird · bina awanî · altyapı binawanî · ağ torr · harita xerîta · bayrak beyraqe · top goge · oyuncak kaykil · salıncak kengula · merdiven silimî · çelik polad · demir asin · tuz sole · saman simer · mutfak mitbax† · yastık balişna · burun pirnike · parmak gişte · kemik este · tırnak nengu · karın pîze.
- **Time and measure:** hafta hewte · bu yıl emser · geçen yıl par · yıl dönümü serrgêr† · erken rewî · önce verê · eski (kişi/dönem) verên · eski (eşya) kehen · hemen cade · neredeyse hema-hema · yıllardır bi serran · onlarca bi desan · en az tewr kêmî · oran rêje · nesil az / nesl · yüz se · metrekare metrekare.
- **Language work:** çeviri açarnayîş · çevirmen açarnayox · yazım rastnuştiş · sözlük ferheng · sözcük çeku · cümle cumle · başlık sernuşte · sayfa rîpel · yazı nuşte · masal sanike / estaneke · oyun (tiyatro) kay · söyleşi roportaj / qiseykerdiş · çalıştay komxebate · yazılım çîynerm† · veri done.

## 9. Not Zazaki: forms to replace

| Do not write | Write |
|---|---|
| ji | ra |
| hev- (hevpar, hevkarî, hevserok, hevşaredar) | hem- (hempar, hemkarî, hemserek, hemşaredar) |
| serok, serokatî | serek, serekîye |
| wekhevî | seypêyî |
| parastin, parastiş | pawitiş |
| berxwedan | xoverdayîş |
| daxuyanî | beyanat / eşkerayî |
| naverok | tedeyî |
| pêşangeh | nawitgeh |
| derhêner | rejîsor |
| lîstikvan, lîstik | kaybaz, kay |
| bikarardiş | xebitnayîş |
| danasîn | daşinasnayîş |
| balyoz | sersefîr |
| bijîşk | doktor |
| tenduristî | weşî |
| ewlehî, ewlekarî | emnîyet |
| serbixwe | xoser |
| dilxwaz | zerrîwaz |
| damezrênox | ronayox |
| hespîtal | nêweşxane |
| sedem | sebeb |
| çike | çunke |
| herweha | sewbîna |
| silav | silam |
| "silamanê mi bivîne" | silamanê mi bike |
| can | gan |
| ala | beyraqe |
| girav | girawe |
| Bakur | Vakur |
| însan (where merdim fits) | merdim |
| kehen (for people) | verên |
| neh (9) | new |
| bi rêya | bi rayîrê |
| rû bi rû | rî bi rî |
| serê X (on top of) | X ser o |
| na ra dima | naye ra dima |
| yew ê X-an | X-an ra yew |
| bi dehan | bi desan |

## 10. Sounding like a person

The reader must not be able to tell that a machine wrote the text. Before sending, read it once against this list and rewrite what you find:

- sentences that inflate importance ("gamêka tarîxî", "nîşanê … yo") where the source only reports a fact;
- a clause tacked onto the end of a sentence that adds vague meaning;
- "tena X ney, Y zî" and "X nîyo, Y o" used as a habit;
- lists of exactly three, again and again;
- a wise-sounding short sentence closing each paragraph;
- "Dersa … na ya:", "Hîrê çîyî muhîm ê:" and similar signposts;
- bold labels opening list items, bold scattered for emphasis (bold is reserved for unsure words);
- a closing summary or a hopeful last sentence that the source does not have;
- unnamed sources ("pisporî vanê");
- a different synonym for the same thing in every sentence. Repeat the word.

## 11. Before you send

1. Facts: every number, name, date and quotation matches the source.
2. Every noun before de / ra / rê / reyde / ser o is in the oblique.
3. No postposition stands after a verb.
4. Past transitive verbs: agent oblique, verb agrees with the object.
5. No comma beside a conjunction.
6. No Turkish letter, no "ji", no hev-.
7. Feminine -e dropped before the copula.
8. Unsure and coined words are bold.
9. The text reads as if a Zazaki speaker wrote it, with no line that mirrors the source sentence.

## 12. Open questions (ask, do not decide silently)

| Item | Evidence so far |
|---|---|
| `cemîyet`, `şîdet` | the gender list above says masculine, the local dictionary says feminine |
| `qesr`, `tablo` | the gender list above says feminine, the local dictionary says masculine |
| `wext`, `camî`, `kuçe`, `dewr` | the gender list above says masculine, the local dictionary has both genders |
| `rejîm` | the gender list above says masculine, no noun record in the local dictionary |

## 13. Checked against the online Vate dictionary (2026-12-29)

`sözcük` çekuye, kelîme · `parmak` bêçike, engişte · `tırnak` nenûg (variant nengu) · `perşembe` panşeme (the guide has pancşeme; both accepted) · `resim` nîgar, resim (variant resm) · `selam` selom, silam, selam · `hastane` nêweşxane, xestexane · `başkan` serek · `ağ` torre (similar-words list) · `nesil` nesl, nesil, soy.
