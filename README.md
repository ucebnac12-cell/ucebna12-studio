# Učebna č.12 – studio

Produkční systém kanálu Učebna č.12: Claude Code agenti + skripty pro přepis, střih, grafiku, render a zvuk.

## První spuštění (PC Honzík)
```powershell
cd $HOME
git clone https://github.com/ucebnac12-cell/ucebna12-studio
cd ucebna12-studio
powershell -ExecutionPolicy Bypass -File setup.ps1
claude
```

## Jak s tím pracovat (v Claude Code) – podrobně v TAHAK.md
| Napiš | Co se stane |
|---|---|
| `/novinky` | projde `H:\Ucebna\Vstup`, navrhne co s novými soubory |
| `/short <projekt>` | hotový Short (náhled ke schválení → final) |
| `/video <projekt>` | dlouhé video (série / moderátorka) + WAV pro Davida + metadata |
| `/scenar <téma>` | scénář s ověřenými zdroji |
| `/analyza` | analýza kanálu a doporučení |
| `/rezim usporny` | šetření limitu (samostatny / usporny / minimalni) |
| „schvaluji“ | finální render po náhledu |

Vstup: složka na každé video v `H:\Ucebna\Vstup\<nazev>\` (zvuk ze Zoomu, záběry z Canonu, scénář).
Výstup: `H:\Ucebna\Projekty\<datum>_<nazev>\VYSTUP\`.

## Struktura
- `CLAUDE.md` – hlavní pravidla (krátké) · `docs/` – znalosti · `.claude/skills/` – postupy · `.claude/agents/` – agenti
- `ucebna/` – skripty (prepis, strih, sync, moderatorka, engine/, sfx, hudba, mix, kontrola, projekt, analytika)
- `assets/fonts` – písma (OFL) · média nikdy do Gitu

Po každé větší změně: `git add -A; git commit -m "…"; git push` (agent to dělá sám).
