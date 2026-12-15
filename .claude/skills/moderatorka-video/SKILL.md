---
name: moderatorka-video
description: Střih videa s moderátorkou (Canon 250D + Zoom H1, zvuk z natáčení + VOICEOVER) včetně grafiky a dvou stop pro Davida.
---

# Video s moderátorkou

Vstup v `H:\Ucebna\Vstup\<projekt>\`: `MVI_*.MP4` (Canon, FullHD 25p, se zvukem pro synchronizaci), `ZOOM*.WAV`
(Zoom H1 + Synco S6E), `scenar.md`. VO soubor začíná slovem „VOICEOVER“.

## Postup
1. `python -m ucebna.moderatorka analyza <vstup> --projekt <projekt>` – přepisy, VO/NAT, synchronizace.
   Synchronizace se skóre < 4 → ukaž Honzovi (klip, čas) a nepokračuj s ním naslepo.
2. **Výběr pokusů** (skill `strih-hlasu`): `strih.json` se zdroji ZOOM*. NAT úseky = moderátorka v obraze,
   VO úseky = grafika přes celou obrazovku. Ověř, že každý NAT úsek má záběr z kamery (jinak upozorni).
3. `python -m ucebna.moderatorka sestav --projekt <projekt> --nahled` → zaklad, `hlas_NAT.wav`, `hlas_VO.wav`, `timeline.json`.
4. **Grafika** `scenes.py` → `grafika.html` se `Scena('long', transparent=True)`:
   - jmenovka v prvním NAT záběru: „Moderuje: <jméno>“ (lab v rámečku, vlevo dole, 4 s),
   - během VO plná grafika (prvek s neprůhledným pozadím přes celé plátno) – styl kanálu, neon střídmě,
   - během NAT jen popisky, čísla, termíny (spodní třetina, nepřekrývat obličej – střed obrazu nech volný),
   - výzva k odběru ~60 %, konec 15–20 s s rámečky pro koncovou obrazovku + logo, podpisová věta.
5. `python -m ucebna.moderatorka slozit --projekt <projekt> --nahled` → `nahled.mp4` pro Honzu.
6. Po „schvaluji“: `sestav` + `slozit` bez `--nahled` → `VYSTUP\video_final.mp4`, `VYSTUP\hlas_NAT.wav`, `VYSTUP\hlas_VO.wav`.

## Pro Davida
Dvě stopy stejné délky jako video, začínají v 0:00: NAT (zvuk z natáčení) a VO. Neupravené (původní formát Zoomu),
ticho tam, kde mluví druhá stopa. Ve videu je jen provizorní součet obou.
