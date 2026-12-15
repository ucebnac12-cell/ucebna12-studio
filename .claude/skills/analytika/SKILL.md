---
name: analytika
description: Pravidelná analýza kanálu (týdně a 2/7 dní po vydání), doporučení podle dat, aktualizace docs/kanal.md.
---

# Analytika

## Data
- `python -m ucebna.analytika snimek` → `data/analytika/<datum>.json` (videa, zhlédnutí, retence %, odběry).
  Nastavení API: `docs/nastaveni_api.md`.
- CTR a zobrazení API nemá → Honza pošle screenshot/export ze Studia, zapiš do `data/analytika/ctr.csv`
  (`datum,video,zobrazeni,ctr`).

## Kdy
- **Týdně v neděli** (nebo když Honza řekne „analýza“): souhrn týdne.
- **48 h a 7 dní po vydání** velkého videa: rychlá kontrola obalu.

## Report (do `data/analytika/report_<datum>.md`, Honzovi jen shrnutí 5–8 řádků)
1. Co se změnilo (odběry, zhlédnutí týden/týden, nejlepší a nejhorší video týdne).
2. Diagnóza podle vzorce: **nízké CTR (< 3 %) a dobrá retence (> 40 %) = špatný obal** → navrhni nový název/náhled;
   dobré CTR a nízká retence = slabý začátek/obsah → co změnit ve střihu/scénáři; obojí dobré = téma posílit (Short, navazující díl).
3. Série vs. moderátorka vs. Shorty – co nese odběry.
4. **1–3 konkrétní akce** na další týden (ne obecné rady).
5. Aktualizuj tabulku „Data“ v `docs/kanal.md`, když se něco podstatně změní.

Buď opatrný se závěry z 1–2 videí; uváděj, kolik dat máš.
