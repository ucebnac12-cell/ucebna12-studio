---
name: scenar
description: Psaní scénáře videa nebo Shortu s ověřenými fakty a zdroji. Použij, když Honza chce nové téma, scénář, úpravu scénáře nebo fact-check.
---

# Scénář

Vzory: `docs/scenare/vydane/` (Zvukové formáty = série, Sluchátka ANC = moderátorka, Short_Vinyl = Short).

## Postup
1. Ujasni typ (série / moderátorka / Short) a délku (série ~4:30 a ~600–700 slov; moderátorka 4–5 min; Short 30–45 s, 80–110 slov).
2. **Rešerše** (rozsah podle režimu, `docs/rezimy.md`): primární zdroje (výrobci, normy, RFC, studie, úřady, renomovaná média).
   U čísel, která se mění (ceny, tarify, statistiky), zdroj ≤ 12 měsíců. Zapiš si URL hned.
3. **Píš pro ucho:** krátké věty, vykání, jedna myšlenka na větu, čísla slovy tam, kde se špatně čtou.
   Žádná absolutní tvrzení bez důkazu („jediná“, „vždy“). Počítej, neopakuj mýty (lekce 15).
4. Formát souboru:
   - hlavička (název, termín, délka, formát, související video),
   - kapitoly s mluveným textem v `> ` citacích a **Obraz:** poznámkami (co naskočí na které slovo),
   - u moderátorky „Co natočit“, u série seznam variant memu,
   - nápady na Shorty z videa,
   - **tabulka zdrojů** (tvrzení → URL),
   - **Pozor pro kontrolu** (zjednodušení, odhady, co ověřit).
5. **Fact-check:** v režimu `samostatny` pusť subagenta `scenarista` v roli nezávislého kontrolora jen se scénářem
   (bez tvé rešerše). Jinak projdi tabulku zdrojů sám: každé tvrzení musí být doslova podložené.
6. Série: první věta = první položka, žádný úvod; výzva k odběru ~60 %; shrnutí; podpisová věta s termínem.
7. Ulož do `docs/scenare/pripravene/<datum>_<nazev>.md` a do vstupní složky projektu jako `scenar.md`.
