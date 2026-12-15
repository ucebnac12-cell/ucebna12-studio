---
name: nahledy
description: Návrh 2–3 náhledových obrázků (thumbnail 1280×720) k videu podle stylu posledních videí kanálu.
---

# Náhledy

1. **Nastuduj styl:** stáhni náhledy posledních 6 videí (`https://i.ytimg.com/vi/<id>/maxresdefault.jpg`, id z
   `data/analytika/` nebo ze stránky kanálu) do `H:\Ucebna\Assets\nahledy_reference\` a prohlédni je zmenšené v jednom archu.
   Zapiš do `docs/znacka.md` (sekce Náhledy) co mají společné, pokud se to změnilo.
2. **Pravidla, která platí:** 1 hlavní věc, max 3 slova, Montserrat Black 900, vysoký kontrast, čitelné na mobilu
   (zkontroluj zmenšené na 320×180). Žádné cizí logo, žádné fotky skutečných lidí.
   **Série = vždy dlaždice** (mřížka položek s meme variantami a bílými popisky, jako 8 obrazových formátů).
3. Vyrob 2–3 varianty jako HTML 1280×720 (`Scena` nelze – použij vlastní HTML se stejnými písmy z `assets/fonts`)
   a vyfoť Playwrightem → `VYSTUP\nahledy\A.jpg, B.jpg, C.jpg`. U moderátorky použij snímek z kamery
   (`ffmpeg -ss <čas> -i klip -frames:v 1`), vyber výraz obličeje s emocí.
4. Varianty musí být **odlišné hypotézy** (např. A = dlaždice, B = jedna věc zblízka, C = otázka) – kvůli testu.
