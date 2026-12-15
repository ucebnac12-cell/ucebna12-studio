---
name: strih-hlasu
description: Výběr pokusů z nahrávky a střih hlasu jen v pauzách. Použij u každého videa i Shortu, kde se stříhá namluvený hlas (Zoom WAV).
---

# Střih hlasu

## Postup
1. **Přepis zdroje** (GPU, jednorázově):
   `.venv\Scripts\python -m ucebna.prepis <WAV> --out <projekt>\prepisy\<jmeno>.prepis.json --prompt "<termíny ze scénáře>"`
   → čti `…prepis.txt` po částech, ne celé najednou u dlouhých nahrávek.
2. **Zkontroluj prvních 5 s** (lekce 2) – nezačíná nahrávka rovnou slovem? Pak `uvod` ber jen z dostupného ticha.
3. **Porovnej se scénářem větu po větě.** Z opakovaných pokusů ber **poslední povedený**. Pokus je vadný, když:
   je přerušený, má přeřek, chybí slovo, nebo Honza začal znovu. Krátké začátky („mobil…“) vynech.
4. **Napiš `strih.json`** (formát v hlavičce `ucebna/strih.py`):
   - úsek = celá věta nebo několik vět z jednoho pokusu, `od`/`do` kousek PŘED prvním a ZA posledním slovem (±0,15 s; skript si řečové hrany najde sám),
   - `"blok": true` na začátku nové sekce (série: přechod dlaždic → `mezera_blok: 1.1`; Short: 0.34),
   - Short: `mezera 0.22–0.26`; long: `mezera 0.26–0.3`,
   - **smyčka Shortu**: poslední úsek `"konec_slovem": true`, `do` = konec posledního slova z `words` + 0,02 s.
5. **Spusť střih:** `.venv\Scripts\python -m ucebna.strih strih.json --out hlas.wav --timeline timeline.json --prepis prepisy\*.prepis.json`
6. **Ověř:** `python -m ucebna.kontrola prepis hlas.wav --out kontrola.txt` → porovnej se scénářem. U smyčky navíc
   `kontrola konec` – nesmí obsahovat nic za posledním slovem.
7. **Číslovky** (lekce 6): když přepis ukazuje jiné číslo než scénář, je to skoro vždy chyba přepisu – ale napiš
   Honzovi čas, ať si to poslechne.

## Nikdy
- neořezávej slova podle prahu hlasitosti, nevkládej digitální ticho, nenormalizuj/nefiltruj zvuk pro Davida,
- nespojuj dva pokusy uprostřed věty (jen když to jinak nejde – a pak to nahlas řekni).

## Výstup pro Davida (long)
`hlas.wav` ze `strih.py` je už v původním formátu Zoomu (96 kHz / 32 bit) bez úprav → zkopíruj do `VYSTUP\hlas_pro_Davida.wav`.
Moderátorka: `hlas_NAT.wav` + `hlas_VO.wav` (skill `moderatorka-video`).
