# Scénář: Jak sluchátka vyrobí ticho? | Potlačení hluku (ANC)

- **Série:** Jak to funguje · playlist Zvuk
- **Formát:** kombinovaný. Moderátorka jen v háčku, slibu, jednom klíčovém momentu, výzvě k odběru a závěru (houpačka pod vrbou). Zbytek je namluvený hlas (VO) přes grafiku v sešitovém stylu.
- **Cílová délka:** ~4:45 (cca 640 slov řeči při ~135 slovech/min)
- **Náhled:** sluchátka + text „ZVUK RUŠÍ ZVUK“ (varianty A/B/C udělá `/nahledy`)
- **Podpisový termín do závěru:** destruktivní interference
- **Ke kontrole faktů:** místa označená ⚠ (zdroje na konci)

---

## Háček (0:00–0:08) · MODERÁTORKA

> Tahle sluchátka vám do uší pořád pouštějí zvuk. I když zrovna nic nehraje. A právě díky tomu slyšíte ticho.

**Obraz:** moderátorka si nasazuje sluchátka; na „ticho“ punch-in 115 %. Klíčové slovo na obrazovce: **ZVUK = TICHO?**

## Slib (0:08–0:18) · MODERÁTORKA

> Za pět minut budete vědět, jak sluchátka ticho „vyrobí“, proč v letadle zmizí motory, ale hlas souseda ne, a proč vám z toho někdy zalehne v uších.

**Obraz:** lower third **„Moderuje: [jméno]“** (po háčku, ~5–8 s).

---

## Kapitola 1 · Zvuk proti zvuku (0:18–1:10) · VO

> Zvuk je vlnění vzduchu. Vzduch se střídavě trochu stlačí a zase uvolní. Nakreslíme to jako vlnu: kopec, údolí, kopec, údolí.
>
> Teď si představte druhou vlnu. Úplně stejnou, jen obrácenou. Kde má první kopec, má druhá údolí.
>
> Když se potkají, kopec vyplní údolí. Výsledek? Rovná čára. Ticho.
>
> Fyzici tomu říkají destruktivní interference. A té obrácené vlně se u sluchátek říká antihluk.
>
> Takže sluchátka hluk neblokují. Ona ho přehrávají. Jen obráceně.

**Obraz:** titulek kapitoly „01 Zvuk proti zvuku“. Ruční kresba fixou: modrá vlna (hluk), červená obrácená vlna (antihluk), sečtení do rovné čáry. Klíčová slova: **destruktivní interference**, **antihluk**.
**Zvuková ukázka (vlastní, bez licence):** 3 s tónu 150 Hz → přidá se tentýž tón s obrácenou fází → ticho. Střihač vyrobí ffmpegem. Divák to uslyší na vlastní uši.
**SFX:** `vlastni/fixa_tah` při kreslení, `vlastni/ding` na „Ticho“.

## Kapitola 2 · Mikrofony venku i uvnitř (1:10–2:00) · VO + MODERÁTORKA

> Aby sluchátka mohla hluk obrátit, musí ho nejdřív slyšet. Proto mají mikrofony.
>
> Mikrofon zvenku na mušli zachytí hluk dřív, než dorazí k uchu. Tomu se říká dopředná vazba, anglicky feedforward.
>
> Mikrofon uvnitř, těsně u ucha, poslouchá, co z hluku stejně proniklo dovnitř, a dorovná chyby. To je zpětná vazba, feedback. Lepší sluchátka mají obojí. Tomu se říká hybridní potlačení hluku.
>
> Mezi mikrofony a reproduktorem sedí malý čip, signálový procesor. Hluk změří, obrátí a pošle do reproduktoru. Pořád dokola, desítky tisíckrát za sekundu. ⚠

**MODERÁTORKA (klíčový moment, ~5 s):**
> A celé to musí stihnout dřív, než zvuk uletí těch pár centimetrů k vašemu bubínku.

**Obraz:** titulek kapitoly „02 Mikrofony venku i uvnitř“. Řez sluchátkem (kresba): mikrofon venku, mikrofon uvnitř, čip, reproduktor, šipky toku zvuku. Klíčová slova: **feedforward**, **feedback**, **hybridní ANC**, **signálový procesor (DSP)**.

## Kapitola 3 · Proč neztichne všechno (2:00–3:10) · VO

> Teď to zajímavé. Nasaďte si taková sluchátka v kavárně. Hučení kávovaru zmizí, ale hlasy lidí kolem ne. Proč?
>
> Kvůli délce vlny. Hluboký hukot motoru má vlny dlouhé i několik metrů. Mění se pomalu a procesor je snadno dohoní.
>
> Vysoké zvuky mají vlny krátké. Při tisíci hertzích měří jedna vlna jen 34 centimetrů. Stačí zpoždění zlomek milisekundy, a místo na údolí trefíte kopec. Hluk se pak nezmenší. Zesílí.
>
> Proto aktivní potlačení funguje hlavně na hluboké zvuky, zhruba do tisíce hertzů. ⚠ Vysoké zvuky musí zastavit obyčejná překážka: polstrování mušle nebo špunt v uchu. Tomu se říká pasivní izolace.
>
> Dobrá sluchátka tak ztlumí okolní hukot zhruba o 20 až 40 decibelů. ⚠ Pro vaše ucho to je, jako by hluk zeslábl na čtvrtinu až šestnáctinu.
>
> Ideální místo? Letadlo, vlak, autobus. Tam, kde to rovnoměrně a hluboko hučí.

**Obraz:** titulek kapitoly „03 Proč neztichne všechno“. Srovnání vedle sebe (červená × modrá): dlouhá vlna motoru × krátká vlna hlasu. Animace: antihluk se u krátké vlny „opozdí“ a vlny se sečtou do vyšší. Velké číslo **34 cm** a **20–40 dB**. Klíčová slova: **pasivní izolace**.

### Výzva k odběru (~2:55, ~60 % videa) · MODERÁTORKA
> Jestli vás překvapilo, že sluchátka hluk vlastně přehrávají, dejte odběr. Takových věcí máme víc.

**Obraz:** animace tlačítka odběru (2 s).

## Kapitola 4 · Nápad z ubrousku (3:10–3:50) · VO

> Mimochodem, ten princip si nechal patentovat německý vědec Paul Lueg už ve třicátých letech minulého století. ⚠ Tehdejší elektronika na něj ale byla moc pomalá.
>
> Do praxe ho dotáhl až inženýr Amar Bose. V roce 1978 letěl ze Curychu do Bostonu a přes hukot motorů neslyšel hudbu ve sluchátkách. Tak začal počítat. Prý na papírový ubrousek.
>
> V roce 1986 nosili jeho prototypy piloti letadla Voyager při letu kolem světa bez mezipřistání. A první sluchátka s potlačením hluku se začala prodávat v roce 1989. ⚠

**Obraz:** titulek kapitoly „04 Nápad z ubrousku“. Časová osa kreslená fixou: 1930s patent → 1978 let → 1986 Voyager → 1989 prodej. **Žádné fotky Boseho ani jiných osob** (pravidlo brandu): jen kresba letadla, ubrousku s rovnicí, časová osa.

## Kapitola 5 · Zalehlé uši a režim průchodnosti (3:50–4:25) · VO

> Možná znáte tenhle pocit: zapnete potlačení hluku a v uších vám zalehne, jako v letadle. Tlak v uchu se přitom nemění. Jen mozek nejspíš ten náhlý úbytek hlubokých tónů vyhodnotí jako změnu tlaku. ⚠
>
> A režim průchodnosti, kdy i se sluchátky slyšíte okolí? Používá stejné mikrofony, jen obráceně. Zvuk zvenku nepotlačí, ale pustí vám ho do uší.
>
> A ještě jedna věc: celé to funguje jen v malém prostoru těsně u vašeho ucha. O metr dál by ta obrácená vlna byla jen další hluk.

**Obraz:** titulek kapitoly „05 Zalehlé uši“. Kresba ucha s otazníkem; přepínač ANC ↔ průchodnost; kruh „zóny ticha“ kolem ucha.

---

## Závěr (4:25–4:55) · MODERÁTORKA (houpačka pod vrbou)

> Takže sluchátka ticho nevyrábějí tak, že by zvuk zastavila. Přehrávají hluk obráceně a dvě vlny se navzájem vyruší.
>
> A teď vy: kde byste potlačení hluku potřebovali nejvíc? V MHD, v práci, nebo doma? Napište nám to do komentářů.
>
> Článek i se schématy najdete na zkoumatko.cz. A jestli se vám video líbilo, dejte like a odběr.
>
> A až budete příště známým vyprávět, co jste se dnes naučili, řekněte jim radši o destruktivní interferenci. A nezapomínejte, zvědavost otevírá dveře poznání.

**Obraz:** mockup mobilu s článkem na zkoumatko.cz vlevo (3–5 s; jen pokud článek vyjde, jinak text „zkoumatko.cz“). Podpisovou větu nekrátit. Pod ní koncová obrazovka (15 s).
**Připnutý komentář:** stejná otázka (MHD / práce / doma).

---

## Co natočit (moderátorka, ~20 min natáčení)
1. Háček + slib (studio, se sluchátky; 3 takes)
2. Věta z kapitoly 2 („…k vašemu bubínku“)
3. Výzva k odběru
4. Závěr na houpačce pod vrbou
5. B-roll: detail sluchátek (mikrofony na mušli), nasazování, přepínání ANC, cesta v MHD

## Návrhy Shorts z tohoto videa
1. **Zvuk, který ruší zvuk:** zvuková ukázka z kapitoly 1 (obrácený tón = ticho)
2. **Proč sluchátka nezastaví hlasy?:** kapitola 3
3. **Proč vám ze sluchátek zalehne v uších?:** kapitola 5

## Zdroje pro kontrolu faktů ⚠
- Princip (antihluk se stejnou amplitudou a opačnou fází, nejúčinnější na nízké frekvence): IEEE TechNav, *Active noise reduction*. https://technav.ieee.org/topic/active-noise-reduction/
- Praktické ANC zhruba do 1–2 kHz, výš pasivní izolace: IEEE TechNav, *Noise Cancelling*. https://technav.ieee.org/topic/noise-cancelling/
- Feedforward / feedback / hybrid, běžně 20–40 dB (= čtvrtina až šestnáctina): SoundGuys. https://www.soundguys.com/what-is-active-noise-cancellation-28344/
- 34 cm při 1 kHz, Voyager 1986, tlak v uších: MakeTechEasier. https://maketecheasier.com/?p=861428
- Lueg (patent podán 1933, prameny uvádějí udělení 1934 i 1936, proto ve scénáři jen „třicátá léta“), Bose 1978, prodej 1989: Headphonesty. https://www.headphonesty.com/2020/10/history-of-noise-cancelling-headphones
- ⚠ „desítky tisíckrát za sekundu“: vzorkovací frekvence DSP se liší podle výrobce. Případně zjednodušte na „neustále“.
- ⚠ Vysvětlení zalehlých uší je převládající výklad, ne jednoznačně prokázaný. Proto je ve scénáři „nejspíš“.
