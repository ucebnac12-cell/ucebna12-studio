"""Kontrola výsledku (šetří limit: obrázky zmenšené, přepis jen potřebných míst).

  python -m ucebna.kontrola arch video.mp4 --casy 1.5 12 30.2 --out arch.jpg   # kontaktní arch snímků
  python -m ucebna.kontrola arch-html video.html --casy 1.5 12 --out arch.jpg   # arch přímo ze scény (bez renderu)
  python -m ucebna.kontrola konec hlas.wav --sekund 1.5                         # přepis konce (smyčka, řez na slově)
  python -m ucebna.kontrola prepis hlas.wav --out kontrola.txt                   # celý přepis střihu po 10 s blocích
"""
import argparse, json, pathlib, subprocess, tempfile
from PIL import Image, ImageDraw
from .config import ffmpeg


def arch(video, casy, out, sirka=360):
    ims = []
    for t in casy:
        tmp = tempfile.NamedTemporaryFile(suffix='.png', delete=False).name
        subprocess.run([ffmpeg(), '-v', 'error', '-y', '-ss', str(t), '-i', str(video), '-frames:v', '1', tmp], check=True)
        ims.append((t, Image.open(tmp).convert('RGB')))
    return _sloz(ims, out, sirka)


def arch_html(html, casy, out, sirka=360):
    from playwright.sync_api import sync_playwright
    meta = json.loads(pathlib.Path(html).with_suffix('.json').read_text(encoding='utf-8'))
    ims = []
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': meta['w'], 'height': meta['h']})
        pg.goto(pathlib.Path(html).resolve().as_uri()); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(500)
        for t in casy:
            pg.evaluate(f'render({t})'); tmp = tempfile.NamedTemporaryFile(suffix='.png', delete=False).name
            pg.screenshot(path=tmp); ims.append((t, Image.open(tmp).convert('RGB')))
        b.close()
    return _sloz(ims, out, sirka)


def _sloz(ims, out, sirka):
    w0, h0 = ims[0][1].size
    th = int(sirka * h0 / w0)
    cols = 4 if w0 > h0 else 6
    rows = (len(ims) + cols - 1) // cols
    sh = Image.new('RGB', (cols * sirka, rows * th), 'black'); d = ImageDraw.Draw(sh)
    for i, (t, im) in enumerate(ims):
        x, y = (i % cols) * sirka, (i // cols) * th
        sh.paste(im.resize((sirka, th)), (x, y)); d.text((x + 6, y + 4), f'{t:.2f}', fill='yellow')
    sh.save(out, quality=85)
    return out


def prepis_useku(audio, useky):
    from .prepis import model, prepis
    m = model(); res = []
    for a, b in useky:
        segs = prepis(audio, a, b, m)
        res.append((a, b, ' '.join(s['t'] for s in segs)))
    return res


def main():
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest='cmd')
    a1 = sub.add_parser('arch'); a1.add_argument('video'); a1.add_argument('--casy', nargs='+', type=float); a1.add_argument('--out', default='arch.jpg')
    a2 = sub.add_parser('arch-html'); a2.add_argument('html'); a2.add_argument('--casy', nargs='+', type=float); a2.add_argument('--out', default='arch.jpg')
    a3 = sub.add_parser('konec'); a3.add_argument('audio'); a3.add_argument('--sekund', type=float, default=1.5)
    a4 = sub.add_parser('prepis'); a4.add_argument('audio'); a4.add_argument('--blok', type=float, default=10); a4.add_argument('--out', default='kontrola.txt')
    a = ap.parse_args()
    if a.cmd == 'arch':
        print(arch(a.video, a.casy, a.out))
    elif a.cmd == 'arch-html':
        print(arch_html(a.html, a.casy, a.out))
    elif a.cmd in ('konec', 'prepis'):
        import soundfile as sf
        d = sf.info(a.audio).duration
        useky = [(max(0, d - a.sekund - 1.0), d)] if a.cmd == 'konec' else [(t, min(d, t + a.blok)) for t in range(0, int(d) + 1, int(a.blok))]
        res = prepis_useku(a.audio, useky)
        txt = '\n'.join(f'[{x:7.2f}–{y:7.2f}] {t}' for x, y, t in res)
        if a.cmd == 'prepis':
            pathlib.Path(a.out).write_text(txt, encoding='utf-8'); print('→', a.out)
        else:
            print(txt)


if __name__ == '__main__':
    main()
