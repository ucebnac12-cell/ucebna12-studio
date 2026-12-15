"""Render scény (HTML) do videa. Snímek se fotí jen když se něco změnilo (statické úseky se neopakují).

  python -m ucebna.engine.render video.html --out nahled.mp4 --nahled [--audio mix.wav]
  python -m ucebna.engine.render video.html --out video_final.mp4 [--audio mix.wav]
  python -m ucebna.engine.render grafika.html --out overlay.mov --alpha      (průhledná grafika pro moderátorku)

--nahled: poloviční fps a 540p → rychlý náhled ke schválení (časování je stejné jako ve finálu).
"""
import argparse, json, pathlib, shutil, tempfile, sys
from ..config import cfg, ffmpeg, run, has_nvenc


def frames(html, outdir, fps, delka, alpha=False, scale=1.0, od=0.0):
    from playwright.sync_api import sync_playwright
    meta = json.loads(pathlib.Path(html).with_suffix('.json').read_text(encoding='utf-8'))
    W, H = meta['w'], meta['h']
    outdir = pathlib.Path(outdir); outdir.mkdir(parents=True, exist_ok=True)
    N = int(round((delka - od) * fps))
    seq, last, lastf = [], None, None
    ext = 'png' if alpha else 'jpg'
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=scale)
        pg.goto(pathlib.Path(html).resolve().as_uri())
        pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(600)
        for i in range(N):
            k = pg.evaluate(f'render({od + i / fps})')
            if k != last:
                lastf = outdir / f'{i:06d}.{ext}'
                if alpha:
                    pg.screenshot(path=str(lastf), type='png', omit_background=True)
                    from PIL import Image                       # neprůhledný PNG se uloží jako RGB → sjednotit na RGBA
                    im = Image.open(lastf)
                    if im.mode != 'RGBA':
                        im.convert('RGBA').save(lastf)
                else:
                    pg.screenshot(path=str(lastf), type='jpeg', quality=93)
                last = k
            seq.append(lastf)
            if i % 250 == 0:
                print(f'  snímek {i}/{N}', file=sys.stderr, flush=True)
        b.close()
    lst = outdir / 'frames.txt'
    with open(lst, 'w', encoding='utf-8') as f:
        prev, cnt = None, 0
        for s in seq + [None]:
            if s != prev and prev is not None:
                f.write(f"file '{prev.as_posix()}'\nduration {cnt / fps:.6f}\n"); cnt = 0
            prev = s; cnt += 1
        f.write(f"file '{seq[-1].as_posix()}'\n")
    return lst


def encode(lst, out, fps, audio=None, alpha=False, nahled=False, delka=None):
    c = cfg()['video']
    cmd = [ffmpeg(), '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lst)]
    if audio:
        cmd += ['-i', str(audio)]
    vf = f'fps={fps}'
    if alpha:
        cmd += ['-vf', vf, '-c:v', 'qtrle', '-pix_fmt', 'argb']
    else:
        if nahled:
            vf += f",scale=-2:{c['nahled_vyska']}"
        vf += ',format=yuv420p'
        cmd += ['-vf', vf]
        if has_nvenc():
            cmd += ['-c:v', 'h264_nvenc', '-preset', 'p5', '-cq', str(c['crf_final'] + (8 if nahled else 0)), '-b:v', '0']
        else:
            cmd += ['-c:v', 'libx264', '-preset', c['preset'], '-crf', str(c['crf_final'] + (8 if nahled else 0))]
    if audio:
        cmd += ['-map', '0:v', '-map', '1:a', '-c:a', 'aac', '-b:a', '256k' if not nahled else '128k', '-ar', '48000', '-shortest']
    if delka:
        cmd += ['-t', f'{delka:.3f}']
    if not alpha:
        cmd += ['-movflags', '+faststart']
    cmd += [str(out)]
    run(cmd)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('html'); ap.add_argument('--out', required=True); ap.add_argument('--audio')
    ap.add_argument('--nahled', action='store_true'); ap.add_argument('--alpha', action='store_true')
    ap.add_argument('--delka', type=float)
    a = ap.parse_args()
    meta = json.loads(pathlib.Path(a.html).with_suffix('.json').read_text(encoding='utf-8'))
    delka = a.delka or meta['delka']
    fps = cfg()['video']['fps'] / (2 if a.nahled else 1)
    tmp = pathlib.Path(tempfile.mkdtemp(prefix='frames_'))
    try:
        lst = frames(a.html, tmp, fps, delka, alpha=a.alpha, scale=0.5 if a.nahled else 1.0)
        encode(lst, a.out, cfg()['video']['fps'], a.audio, a.alpha, a.nahled, delka)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print('hotovo →', a.out)


if __name__ == '__main__':
    main()
