"""Správa projektů a vstupní složky.

  python -m ucebna.projekt novinky              # co je nového ve H:/Ucebna/Vstup (nezpracované složky)
  python -m ucebna.projekt zaloz <nazev> --typ short|serie|moderatorka [--datum 2026-12-19]
  python -m ucebna.projekt kapitoly <timeline.json> --sekce sekce.json   # kapitoly do popisku

Struktura projektu (H:/Ucebna/Projekty/<datum>_<nazev>/):
  projekt.json   typ, stav (prepis → vyber → nahled → schvaleno → final → vydano), zdroj, poznámky
  scenar.md      kopie scénáře
  prepisy/       přepisy zdrojových nahrávek
  strih.json     výběr pokusů (agent)
  timeline.json  časová osa po střihu (+ slova)
  scenes.py      grafika (agent), → video.html / grafika.html
  efekty.json    zvukové efekty (Shorty)
  nahled.mp4     low-res ke schválení
  VYSTUP/        hotové soubory pro Honzu: video_final.mp4, hlas*.wav, metadata.md, nahledy/
"""
import argparse, datetime, json, pathlib, shutil
from .config import cesta, jload, jsave

STAVY = ['prepis', 'vyber', 'nahled', 'schvaleno', 'final', 'vydano']


def novinky():
    vstup, proj = cesta('vstup'), cesta('projekty')
    hotove = set()
    for p in proj.glob('*/projekt.json'):
        hotove.add(jload(p).get('vstup', ''))
    nove = []
    for d in sorted(vstup.iterdir()):
        if d.is_dir() and str(d) not in hotove:
            soubory = [f.name for f in d.iterdir() if f.is_file()]
            nove.append({'slozka': str(d), 'soubory': soubory})
    return nove


def zaloz(nazev, typ, datum=None, vstup=None):
    datum = datum or datetime.date.today().isoformat()
    d = cesta('projekty') / f'{datum}_{nazev}'
    (d / 'prepisy').mkdir(parents=True, exist_ok=True); (d / 'VYSTUP').mkdir(exist_ok=True)
    src = pathlib.Path(vstup) if vstup else cesta('vstup') / nazev
    meta = {'nazev': nazev, 'typ': typ, 'datum_vydani': datum, 'stav': 'prepis', 'vstup': str(src), 'historie': []}
    if not (d / 'projekt.json').exists():
        jsave(meta, d / 'projekt.json')
    for f in src.glob('*.md') if src.exists() else []:
        shutil.copy(f, d / 'scenar.md')
    return d


def stav(projekt, novy, poznamka=''):
    p = pathlib.Path(projekt) / 'projekt.json'
    m = jload(p); m['stav'] = novy
    m['historie'].append({'cas': datetime.datetime.now().isoformat(timespec='minutes'), 'stav': novy, 'poznamka': poznamka})
    jsave(m, p)


def kapitoly(sekce):
    """sekce = [(cas_s, nazev)] → text kapitol pro YouTube (první musí být 00:00, min. 3, každá ≥ 10 s)."""
    out = []
    for i, (t, n) in enumerate(sekce):
        t = 0 if i == 0 else t
        out.append(f'{int(t // 60):02d}:{int(t % 60):02d} {n}')
    return '\n'.join(out)


def main():
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest='cmd')
    sub.add_parser('novinky')
    z = sub.add_parser('zaloz'); z.add_argument('nazev'); z.add_argument('--typ', required=True, choices=['short', 'serie', 'moderatorka']); z.add_argument('--datum'); z.add_argument('--vstup')
    k = sub.add_parser('kapitoly'); k.add_argument('sekce_json')
    s = sub.add_parser('stav'); s.add_argument('projekt'); s.add_argument('novy', choices=STAVY); s.add_argument('--poznamka', default='')
    a = ap.parse_args()
    if a.cmd == 'novinky':
        print(json.dumps(novinky(), ensure_ascii=False, indent=1))
    elif a.cmd == 'zaloz':
        print(zaloz(a.nazev, a.typ, a.datum, a.vstup))
    elif a.cmd == 'kapitoly':
        print(kapitoly(json.load(open(a.sekce_json, encoding='utf-8'))))
    elif a.cmd == 'stav':
        stav(a.projekt, a.novy, a.poznamka)


if __name__ == '__main__':
    main()
