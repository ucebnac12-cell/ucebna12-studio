# Lekce – co se už pokazilo a jak tomu předejít

Každá lekce = skutečná chyba z prosince 2026. Nové lekce sem přidávej (datum, co se stalo, pravidlo).

## Zvuk a střih
1. **„Gate“ efekt / usekávání hlasu.** Střih na hraně slova podle prahu hlasitosti uřízl tiché začátky a doznívání
   slov; mezery byly digitální nula → šum místnosti mizel a naskakoval. **Pravidlo:** slova nikdy neořezávej; každý
   spoj leží uprostřed pauzy (polovina pauzy = doznívání předchozí věty, polovina = nádech před další), crossfade 30 ms,
   žádné vkládané ticho. Implementace: `ucebna/strih.py`.
2. **Useknuté první slovo.** Nahrávka začínala rovnou slovem („WAV“), detekce řeči ho přeskočila.
   **Pravidlo:** vždy zkontroluj prvních 5 s nahrávky v přepisu; Honza ať pouští rekordér pár sekund předem.
3. **Kus přeřeku ve střihu.** Začatá věta zůstala ve střihu (Short o vinylu, ~27 s).
   **Pravidlo:** po střihu vždy přepiš výsledek a porovnej se scénářem větu po větě.
4. **Smyčka Shortu zopakovala větu.** Konec „…mobil měl 40 %“ + začátek „Mobil měl 40 %“ = dvakrát totéž.
   **Pravidlo:** u smyčky končí Short těsně PŘED opakující se větou.
5. **Konec na slově – zbytek dalšího slova.** U „…aspoň víte, proč vám…“ zůstalo „v“. Prahová analýza i přepis se
   pletly (přepis si domýšlel pokračování). **Pravidlo:** řež podle časů slov z faster-whisper (`word_timestamps`),
   konec = konec slova + max 20 ms, fade 12 ms; ověř přepisem jen posledních 1,5 s – nesmí obsahovat nic navíc.
6. **Čísla v přepisu** („740 milionů“ místo „sedmačtyřicet“, „1,5 sekundy“ místo „jedna padesátina“).
   Whisper převádí číslovky špatně. **Pravidlo:** číslovky ověř proti scénáři, a když nesedí, upozorni Honzu na čas.
7. **Zvukař dostal zpracovaný zvuk.** David chce syrovou stopu. **Pravidlo:** long video = WAV v původním formátu
   (96 kHz/32 bit z Zoomu), bez filtrů a normalizace; u moderátorky 2 stopy (NAT + VO).

## Obraz
8. **Text se nevešel / skákal** („42 MB“ přeskakovalo na nový řádek při počítání; „Interface“ na druhém řádku).
   **Pravidlo:** `nowrap` + tabulková čísla + rezervovaná šířka počítadla; kontaktní arch po každé změně.
9. **Gradienty SVG zmizely**, když byl stejný `id` uvnitř skrytého prvku. **Pravidlo:** unikátní id pro každou instanci.
10. **Šipky se špatně posazenými hroty.** **Pravidlo:** hroty počítej z tečny oblouku (viz `icons.repeat`).
11. **Short = zmenšené široké video.** **Pravidlo:** Short se skládá znovu na výšku; spodní ~20 % a pravý okraj
    nechat volné (UI YouTube).
12. **Meme v Shortu.** Honza nechce. Meme jen v sérii; v každém díle jiný.
13. **Shrnutí jako druhý řádek** („SLYŠÍTE ROZDÍL?“ se zalomilo). Nadpisy vždy na jeden řádek a na střed.

## Fakta
14. Tvrzení „9 000 aplikací pořizovalo screenshoty“ bylo špatně (správně: ~9 100 aplikací dynamicky testováno).
15. „4K je z gauče zbytečná“ neplatilo pro 55″ na 2,5 m. **Pravidlo:** počítej, neopakuj zjednodušené mýty.
16. Zastaralá data (Prima 720p, Netflix tarify). **Pravidlo:** u čísel, která se mění, hledej zdroj ≤ 12 měsíců.
17. „Jediná firma“ apod. – absolutní tvrzení bez důkazu vynech.

## Spolupráce
18. Honza chce **návrh → diskuse → realizace**. Velké změny (vzhled, formát) nejdřív navrhni.
19. Před finálním renderem vždy low-res náhled. Honza pak dává konkrétní časy („v 1:11 …“) – časy počítej v
    náhledu stejně jako ve finálu (stejná délka!).
