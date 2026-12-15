# Vizuální systém

Stav: **přechodný**. Kanál nemá hotový brandbook (jen logo). Jednotný vzhled kanálu + zkoumatko.cz je úkol
experimentátora (`docs/experimenty.md`). Do té doby platí:

## Společné pro celý kanál
- Pozadí: téměř černá `#0B0D0A` + jemná mřížka (buňka 77 px při 1920, čáry `rgba(150,160,130,.24)`, 1,5 px), vinětace.
- Písma (v `assets/fonts`, licence OFL):
  - nadpisy / názvy formátů: **Open Sans ExtraBold 800**, bílá,
  - popisky, čísla: **Barlow Condensed 500/600**, VELKÁ PÍSMENA, neon,
  - ručně psané poznámky „křídou“: **Caveat 600**, bílá s křídovou texturou,
  - náhledy: **Montserrat Black 900**.
- Červená = ztráta / chyba / pozor (`#FF5A5A`).
- Logo kanálu (U jako magnet N/S, 1 z plošného spoje, 2 z filmového pásu): `H:\Ucebna\Assets\logo\`.

## Neon podle typu videa (paleta v `ucebna/engine/palety.py`)
| Typ | Neon | Glow |
|---|---|---|
| Série „Vysvětleno za 5 minut“ | tmavě zelená `#35E07A` | `#139A47` / `#0A5F2B` |
| Short – výchozí | stejná zelená | |
| Short – zima/mráz | ledově modrá `#5CD6FF` | `#1A8FD1` / `#0B4F80` |
| Short – Vánoce | červená `#FF4D5E` + zelená | |
| Video s moderátorkou | neon jen střídmě (popisky, čísla, jmenovka) | |
Barvu Shortu vybírej podle tématu; jiné palety může přidat experimentátor.

## Zkoumatko.cz (pro budoucí sjednocení)
WordPress; text Manrope, nadpisy Plus Jakarta Sans; barvy `#1C1B1B`, nadpisy `#1F0A0C`, akcent červená `#E11B14`,
bílé pozadí. Logo lupa.

## Pravidla obrazu
- Žádné fotky skutečných lidí, cizí loga, záběry z filmů, obaly alb. Firmy a produkty jen textem.
- Meme (jen série): obrázek dodá Honza do `H:\Ucebna\Assets\meme\`, nikdy ho nestahuj ani nekresli.
  Do popisku přidej větu „Meme „…“ použit jako parodie/komentář.“
- Grafika musí sedět na řeč: prvek naskočí na slovo, které ho zmiňuje (časování z přepisu po slovech).
- Text nikdy nesmí přetéct ani se zalomit nečekaně (`white-space:nowrap` u nadpisů a čísel, tabulková čísla u počítadel).
