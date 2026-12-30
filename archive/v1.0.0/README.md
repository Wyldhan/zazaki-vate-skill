# Zazaki (Kirmanckî) Vate Standard — AI Proofreading & Translation Skill (Version 1)

**Edition:** Lite (single file), same version as the Full edition (`1.4.0`). The original `v1.0.0` release is kept under the Git tag `v1.0.0`.

A compact, model-agnostic skill file (`SKILL.md`) for proofreading, editing, and translating into **Kirmanckî (Zazakî)** according to the **Vate** written standard. Designed for minimal token overhead and maximum accuracy across any LLM (ChatGPT, Claude, Gemini, Cursor, Antigravity, Codex, etc.).

## Usage

### Option 1: Raw GitHub Link (Any Chat LLM)
Paste the raw URL of `SKILL.md` into your prompt or system instructions:

> *"Follow the rules in `[https://raw.githubusercontent.com/Wyldhan/zazaki-vate-skill/main/archive/v1.0.0/SKILL.md](https://github.com/Wyldhan/zazaki-vate-skill/blob/main/archive/v1.0.0/SKILL.md)` to proofread / translate the text below into Kirmanckî (Zazakî) according to the Vate standard, and run the §11 audit checklist before answering."*

### Seçenek 1 (Türkçe Kullanım): Raw GitHub Linki ile (Herhangi Bir Yapay Zekâ)
Herhangi bir yapay zekâ sohbetine (ChatGPT, Claude, Gemini vb.) `SKILL.md` dosyasının Raw GitHub bağlantısını verip şu talimatı eklemeniz yeterlidir:

> *"Aşağıdaki metni `[https://raw.githubusercontent.com/Wyldhan/zazaki-vate-skill/main/archive/v1.0.0/SKILL.md](https://github.com/Wyldhan/zazaki-vate-skill/blob/main/archive/v1.0.0/SKILL.md)` dosyasındaki kurallara göre Kirmanckî (Zazakî) Vate standardına uygun şekilde redakte et / Türkçeden Zazacaya çevir ve yanıtlamadan önce §11 denetim listesini uygula."*

### Option 2: Agent Skills / IDE Integration
Copy `SKILL.md` into your project's skills directory (e.g., `.agent/skills/`, `.claude/skills/`, or your custom rules folder).

## Sources & Acknowledgments

- **Primary Orthographic Reference:** We benefited directly from ***Rastnuştişê Kirmanckî (Zazakî)*** prepared by **Grûba Xebate ya Vateyî** (*Weşanxaneyê Vateyî*, Istanbul, 2005) as our primary written standard.
- **Special Thanks:** Heartfelt thanks to **Deniz Gündüz**, **Mehmet Ölmez** and **Muzafer Xeylanij** for sharing their invaluable translation experiences.

## License

This project is licensed under the [MIT License](LICENSE).
