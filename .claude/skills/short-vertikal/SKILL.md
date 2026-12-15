---
name: short-vertikal
description: Kompletní výroba Shortu 9:16 (titulky, grafika, efekty, hudba, mix). Použij pro nový namluvený Short i pro Short vystřižený z dlouhého videa.
---

# Short na výšku – hotový produkt

## 1. Zdroj hlasu
- **Nová nahrávka** → skill `strih-hlasu`.
- **Z dlouhého videa** → najdi pasáž v `timeline.json`/přepisu projektu dlouhého videa a ber úseky z **originálního
  Zoom WAV** (ne z mixu). Short musí dávat smysl bez kontextu – první věta = háček. 25–45 s.

## 2. Grafika (`scenes.py` → `video.html`)
```python
from ucebna.engine.scena import Scena, lab, big, title, chalk, counter
from ucebna.engine import ikony as I
tl = json.load(open('timeline.json')); U = [u['t0'] for u in tl['jednotky']]
S = Scena('short', paleta='zelena', delka=tl['delka'])   # paleta dle tématu (docs/znacka.md)
S.shot(U[0], U[2], [(540, 200, title('FLAC', 170), 'cut'), (540, 800, I.file('FLAC', 300, 380), 'pop', 0.4)])
...
S.titulky(tl['slova'])          # vypálené titulky (vždy u Shortu)
S.uloz('video.html')
```
Pravidla:
- **Skládej znovu na výšku** – prvky pod sebou, velké. Nikdy nezmenšuj široké video (lekce 11).
- Obsah drž v y 150–1500 (Scena to u Shortu tlačí do bezpečné zóny automaticky); titulky na y≈1330.
- **Žádný meme** (lekce 12). Vizuální změna každé 2–4 s; prvek naskočí na slovo (časy ze `tl['slova']`).
- Nadpisy a čísla na jeden řádek; jednotky (kb/s, aptX) s `keep=True` (jinak se převedou na velká písmena).
- Konec: **střídej** smyčku a výzvu k odběru (záznam v `data/shorty.json`: poslední konec). Smyčka = poslední
  záběr vizuálně navazuje na první a hlas končí přesně za posledním slovem (lekce 4, 5).

## 3. Zvuk
- `efekty.json` – efekty z `ucebna/sfx.py` (tabulka „Kdy co“ v hlavičce): whoosh na přechody (0,18 s předem),
  pop na čísla, buzz na chybu, ding na ✓ … Nepřehánět: 6–12 efektů na Short.
- `python -m ucebna.sfx efekty.json --delka <s> --out sfx.wav`
- `python -m ucebna.hudba --delka <s> --out hudba.wav` (podpisový podklad kanálu)
- `python -m ucebna.mix --hlas hlas.wav --sfx sfx.wav --hudba hudba.wav --out mix.wav`

## 4. Náhled → schválení → final
- `python -m ucebna.kontrola arch-html video.html --casy …` (6–8 časů) → zkontroluj sám (přetečení, překryvy).
- `python -m ucebna.engine.render video.html --out nahled.mp4 --nahled --audio mix.wav` → pošli Honzovi.
- Po „schvaluji“: `render video.html --out VYSTUP\<nazev>.mp4 --audio mix.wav`.

## 5. Metadata Shortu (`VYSTUP\metadata.md`)
- Název (otázka / překvapení, ≤ 60 znaků), **5 hashtagů** (první #shorts), krátký popis + 🔗 zkoumatko.cz,
  připnutý komentář (otázka na diváky), „Související video“.
- **Instagram Reels** a **TikTok**: stejné video + popisek přizpůsobený síti (TikTok kratší, víc hashtagů dovoleno;
  IG bez odkazu v textu → „odkaz v biu“).
