# Tahák – jak zadávat práci studiu Učebny č.12

Claude desktop → záložka **Code** → prostředí **Local** → složka `C:\Users\Honza\ucebna12-studio`.
Do zprávy napiš `/` a uvidíš všechny příkazy.

---

## 1. Příprava materiálu (vždy první)
Pro každé video jedna složka na disku H:
```
H:\Ucebna\Vstup\<nazev_bez_diakritiky>\
    ZOOM0012.WAV        ← zvuk ze Zoomu (všechny soubory)
    MVI_1234.MP4        ← záběry z Canonu (jen u moderátorky)
    scenar.md           ← scénář
    meme.png            ← jen série: obrázek memu
```
Tipy k nahrávání: rekordér pusť **pár sekund před** první větou · přeřek = zopakuj **celou větu** ·
mezi sekcemi série nech **vteřinu ticha** · VO moderátorky začni slovem **„VOICEOVER“**.

---

## 2. Příkazy

| Příkaz | Kdy | Příklad |
|---|---|---|
| `/novinky` | nevíš, co ve Vstupu čeká | `/novinky` |
| `/short <složka>` | Short z vlastní nahrávky | `/short ohnostroj` |
| `/short <z videa> – <téma>` | Short vystřižený z hotového videa | `/short video_formaty – proč video z iPhonu nejde ve Windows` |
| `/video <složka>` | dlouhé video (série i moderátorka) | `/video video_formaty` |
| `/scenar <téma>` | nový scénář s ověřenými zdroji | `/scenar audio konektory, série, vychází 2. 1.` |
| `/analyza` | čísla kanálu + doporučení | `/analyza` nebo `/analyza jak si vedou Video formáty` |
| `/rezim <režim>` | šetření limitu | `/rezim usporny` |

**Režimy:** `samostatny` (nejvíc sám, nejvíc limitu) · `usporny` (výchozí) · `minimalni` (když dochází limit).

---

## 3. Schvalování

1. Agent pošle **náhled** (nízká kvalita, stejné časování jako finál) + co zkontrolovat.
2. Připomínky piš konkrétně s časem:
   - „v 0:27 je kus přeřeku“
   - „v 1:03 je text moc blízko noty“
   - „konec utni přesně za slovem proč“
   - „ve 2:22 dej na ALAC červené jablko“
3. Když je to dobré: **„schvaluji“** → finální render.

---

## 4. Kde najdu hotové soubory
`H:\Ucebna\Projekty\<datum>_<nazev>\VYSTUP\`

| | Short | Dlouhé video |
|---|---|---|
| Video | hotové s hudbou a efekty | `video_final.mp4` (obraz hotový) |
| Zvuk | – | `hlas_pro_Davida.wav` / `hlas_NAT.wav` + `hlas_VO.wav` |
| Texty | název, 5 hashtagů, popis, komentář, IG + TikTok | `metadata.md` (3 názvy, popis, kapitoly, štítky, komentář) |
| Náhledy | – | `nahledy\A.jpg, B.jpg, C.jpg` |

---

## 5. Užitečné věty (normálně česky)
- „Ať experimentátor zkusí …“ (znělku, novou hudbu, logo, nový styl) – nic nezmění bez tvého schválení
- „Udělej náhledy k …“ / „Navrhni 3 názvy k …“
- „Zkontroluj fakta ve scénáři …“
- „Přidej do lekcí: …“ – když se něco pokazí, ať se to nestane znovu
- „Uprav plán: … vychází …“
- „Udělej z toho Short“ / „Najdi ve videu 3 momenty na Shorty“
- „Ulož a pushni“ – záloha na GitHub (dělá i sám)

---

## 6. Když něco nejde
- Agent hlásí chybu skriptu → napiš „oprav to“ (umí si to dohledat a opravit sám).
- Docházející limit → `/rezim minimalni`, nebo práci dokonči po resetu limitu.
- Nový počítač / reinstalace → `git clone https://github.com/ucebnac12-cell/ucebna12-studio`, pak `setup.ps1`.
- Aktualizace systému z GitHubu: v PowerShellu ve složce `git pull`.
