---
name: serie-5min
description: Díl série „Vysvětleno za 5 minut“ (Honzův hlas, neon, dlaždice, zoom, nosný meme). Použij pro střih dílu série a jeho náhled.
---

# Série „Vysvětleno za 5 minut“

Vzor: *8 obrazových formátů* (4,9 tis.) a *7 zvukových formátů* (10 tis.). Struktura je důvod úspěchu – neměň ji bez Honzy.

## Stavba videa
1. **0:00 dlaždice všech položek** (mřížka 4+3 apod.), 0,15 s → zoom do první dlaždice, popisek vyjede nahoru jako nadpis.
   Žádný úvod – první věta = první položka („Číslo jedna: WAV.“).
2. **Každá sekce**: nadpis (Open Sans 800) + křídový podnadpis (Caveat; celý název, např. „Free Lossless Audio Codec“),
   pak 3–6 záběrů neonové infografiky, prvky naskakují na slova.
3. **Mezi sekcemi** návrat na dlaždici → oddálení na mřížku → zoom do další (`ucebna/engine/serie.py`, `Mrizka.prechody`).
   V hlasu k tomu `"blok": true` + `mezera_blok: 1.1`.
4. **Výzva k odběru ~60 %** (tlačítko ODEBÍRAT s kurzorem, live `click`), mimo dlaždice; další sekce jde z přehledu (`z_prehledu`).
5. **Shrnutí** = celá mřížka, pod dlaždicemi naskakuje použití (`Mrizka.souhrn`).
6. **Otázka do komentářů** (meme A × meme B), **zkoumatko.cz** (vlevo místo pro Honzovu grafiku), **konec 15–20 s**:
   „UČEBNA Č.12“ + logo + 2 prázdné rámečky 700×394 pro koncovou obrazovku YouTube; během podpisu křídou klíčový termín.

## Nosný meme
- Každý díl jiný meme (obrazové: „This is fine“ pes; zvukové: „Panik – Kalm – Panik“). Honza ho dodá do
  `H:\Ucebna\Assets\meme\<projekt>\` – **nikdy ho nestahuj ani nekresli**. Když chybí, navrhni 2–3 vhodné a čekej.
- **Každá položka má svou variantu memu, která ukazuje rozdíl** (PNG = pes bez pozadí, MP3 = Panik s vykousanými kusy,
  FLAC = Kalm se smáčkne a roztáhne, ALAC = Kalm + červené jablko, Opus = rozsekaný na proužky, MIDI = jen textové pokyny).
  Varianty vyráběj úpravou obrázku (PIL: díry, posterizace, ořez, průhlednost) nebo CSS/live animací.
- Do popisku: „Meme „…“ použit jako parodie/komentář.“

## Výstupy (`VYSTUP\`)
- `video_final.mp4` – obraz hotový, zvuk = neupravený hlas (jen pro kontrolu; David dodělá hudbu a SFX),
- `hlas_pro_Davida.wav` – výstup `strih.py` (96 kHz/32 bit, bez úprav),
- `metadata.md` (skill `metadata`), náhledy (skill `nahledy`; u série vždy styl dlaždic).

## Kontrola před odesláním
Kontaktní arch: začátek, každý přechod (X+0,1 / +0,5 / +0,8 / +1,2 / +1,5), výzva, shrnutí, konec. Nadpis musí vyjet
přesně z místa popisku dlaždice; nic nesmí přetékat ani se zalamovat.
