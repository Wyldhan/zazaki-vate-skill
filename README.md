# Zazaki (Kirmanckî) Vate Standard — AI Proofreading & Translation Skill (v.1)


A compact, model-agnostic skill file (`SKILL.md`) for proofreading, editing, and translating into **Kirmanckî (Zazakî)** according to the **Vate** written standard. Designed for minimal token overhead and maximum accuracy across any LLM (ChatGPT, Claude, Gemini, Cursor, Antigravity, Codex, etc.).

## Usage

### Option 1: Raw GitHub Link (Any Chat LLM)
Paste the raw URL of `SKILL.md` into your prompt or system instructions:

> *"Follow the rules in `https://raw.githubusercontent.com/Wyldhan/zazaki-vate-skill/main/SKILL.md` to proofread / translate the text below into Kirmanckî (Zazakî) according to the Vate standard, and run the §11 audit checklist before answering."*

### Seçenek 1 (Türkçe Kullanım): Raw GitHub Linki ile (Herhangi Bir Yapay Zekâ)
Herhangi bir yapay zekâ sohbetine (ChatGPT, Claude, Gemini vb.) `SKILL.md` dosyasının Raw GitHub bağlantısını verip şu talimatı eklemeniz yeterlidir:

> *"Aşağıdaki metni `https://raw.githubusercontent.com/Wyldhan/zazaki-vate-skill/main/SKILL.md` dosyasındaki kurallara göre Kirmanckî (Zazakî) Vate standardına uygun şekilde redakte et / Türkçeden Zazacaya çevir ve yanıtlamadan önce §11 denetim listesini uygula."*

### Option 2: Agent Skills / IDE Integration
Copy `SKILL.md` into your project's skills directory (e.g., `.agent/skills/`, `.claude/skills/`, or your custom rules folder).

## Sürüm 1.2.1 ve sınama

Bu sürüm, önceki ana dalın (v1.0.0) yerine geçen yeni sürümdür. Sözlük betiği (`scripts/word_check.py`) yeniden yazıldı: sözcükler sözlük kökü ve `.aff` önek/eklerine göre çözümleniyor.

Yeni betik bir Vate derlemi olan **75 sayı KV.txt** üzerinde sınandı (toplam 1.655.392 sözcük):

| Durum | Sözcük sayısı | Oran |
|---|---|---|
| known | 1.473.209 | %88,99 |
| unknown | 100.055 | %6,04 |
| variant | 62.799 | %3,79 |
| dialect | 19.250 | %1,16 |
| nonstandard | 79 | %0,005 |

Yorum:

- Derlemdeki sözcüklerin %88,99'u standart sözlükte (kök veya kök + ek) bulundu.
- Standart karşılığı olan lehçe ya da standart dışı biçimlerin (`variant` + `dialect`) toplamı 82.049 sözcük, yani derlemin %4,95'i. Bunların çoğu betik tarafından doğru standart biçime yönlendirildi.
- `unknown` (%6,04) bir hata değildir; betik bilinmeyen sözcüklere düzeltme önermez, bunlar özel ad, alıntı ya da sözlük eksiği olabilir ve insan incelemesi gerekir.
- `known` sayısı yalnızca biçimin sözlükte bir çözümü olduğunu gösterir; ek kombinasyonunun dilbilgisel olarak doğru olduğunu garanti etmez (örneğin `kerdo` `known` döner, ama sonlu geçmiş olarak yanlış olabilir, bkz. SKILL §1.6).

## Sources & Acknowledgments

- **Primary Orthographic Reference:** We benefited directly from ***Rastnuştişê Kirmanckî (Zazakî)*** prepared by **Grûba Xebate ya Vateyî** (*Weşanxaneyê Vateyî*, Istanbul, 2005) as our primary written standard.
- **Special Thanks:** Heartfelt thanks to **Deniz Gündüz** for sharing his invaluable translation experiences and for his foundational grammar work, ***Türkçe Açıklamalı Kürtçe Kırmancca/Zazaca Dil Dersleri*** (*Weşanxaneyê Vateyî*), which shaped the grammatical, morphological, and syntactic rules in this skill.

## License

This project is licensed under the [Creative Commons Attribution-ShareAlike 4.0 International License (CC BY-SA 4.0)](LICENSE). The dictionary and affix data are derived from KurdishHunspell (CC BY-SA 4.0).
