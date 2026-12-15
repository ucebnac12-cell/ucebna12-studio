# Režimy práce (šetření limitu)

Claude Code čerpá ze stejného limitu jako Claude v prohlížeči (tarif Pro: 5hodinový + týdenní limit).
Režim je v `config.yaml` → `rezim`. Honza ho mění slovem („přepni na úsporný“). Když uvidíš varování
o docházejícím limitu, sám přepni o stupeň níž a napiš to jednou větou.

| | samostatny | usporny (výchozí do konce ledna) | minimalni |
|---|---|---|---|
| Výběr pokusů | sám, ukáže seznam | sám, ukáže seznam | sám, bez kontroly přepisem |
| Kontrola výsledku | přepis střihu + kontaktní arch snímků | přepis střihu + 4 snímky | jen přepis konce |
| Iterace grafiky | až 2 kola vlastní kontroly | 1 kolo | žádné |
| Rešerše ke scénáři | 8–15 zdrojů, nezávislý fact-check subagentem | 5–8 zdrojů, vlastní fact-check | jen ověření čísel |
| Reporty | krátký souhrn | 3–6 řádků | 1–2 řádky |
| Subagenti | ano | jen fact-check | ne |

Vždy (ve všech režimech):
- velké výstupy (přepisy, logy) zapisuj do souborů a čti jen potřebné řádky,
- nečti binární soubory, obrázky prohlížej zmenšené (kontaktní arch),
- render/přepis spouštěj na pozadí a čekej, nespouštěj znovu „pro jistotu“.
