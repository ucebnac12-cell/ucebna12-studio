"""Video s moderátorkou: Canon (obraz + referenční zvuk) + Zoom (zvuk z natáčení i VOICEOVER).

1) python -m ucebna.moderatorka analyza <vstup> --projekt <projekt>
     přepis všech ZOOM*.WAV (+ rozpoznání VO podle 1. slova „voiceover“), synchronizace klipů → projekt/analyza.json
2) agent napíše projekt/strih.json (formát jako ucebna.strih; zdroj = ZOOM soubor; NAT = obraz z kamery, VO = grafika)
3) agent napíše projekt/scenes.py → grafika.html (Scena('long', transparent=True)); během VO dává plnou grafiku
   s pozadím (prvek <div style="position:absolute;inset:0;background:…">), během NAT jen popisky/čísla
4) python -m ucebna.moderatorka sestav --projekt <projekt> [--nahled]
     → hlas_NAT.wav + hlas_VO.wav (neupravené, pro Davida), zaklad.mp4 (kamera), video (s grafikou, provizorní zvuk)
"""
import argparse, json, pathlib, re, tempfile, sys, unicodedata
from .config import cfg, ffmpeg, run, jload, jsave, has_nvenc


def _norm(s):
    return unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()


def analyza(vstup, projekt):
    from .prepis import model, prepis, txt
    from .sync import synchronizuj
    vstup, projekt = pathlib.Path(vstup), pathlib.Path(projekt)
    projekt.mkdir(parents=True, exist_ok=True)
    m = model()
    zvuky = []
    for z in sorted(vstup.glob('*.[wW][aA][vV]')):
        segs = prepis(z, m=m)
        pj = projekt / 'prepisy' / (z.stem + '.prepis.json')
        jsave({'zdroj': str(z), 'segmenty': segs}, pj)
        pj.with_suffix('.txt').write_text(txt(segs), encoding='utf-8')
        prvni = next((w['w'] for s in segs for w in s['words']), '')
        vo = re.sub('[^a-z]', '', _norm(prvni)).startswith(('voiceover', 'voice', 'vojs'))
        zvuky.append({'soubor': str(z), 'typ': 'VO' if vo else 'NAT', 'prepis': str(pj), 'prvni_slovo': prvni})
        print(f'{z.name}: {"VO " if vo else "NAT"} „{prvni}“', file=sys.stderr)
    sync = synchronizuj(vstup)
    sync = [s for s in sync if next((z['typ'] for z in zvuky if z['soubor'] == s['zoom']), 'NAT') == 'NAT']
    jsave({'zvuky': zvuky, 'sync': sync}, projekt / 'analyza.json')
    nejiste = [s for s in sync if s['skore'] < 4]
    print(f'→ {projekt / "analyza.json"}  ({len(zvuky)} zvuků, {len(sync)} klipů, nejistých synchronizací: {len(nejiste)})')


def _klip_pro(sync, zoom, s0, L):
    """Klip z kamery, který pokrývá úsek [s0, s0+L] daného Zoom souboru."""
    for s in sync:
        if s['zoom'] == zoom:
            c0 = s0 - s['offset']
            if c0 >= -0.05 and c0 + L <= s['delka'] + 0.05:
                return s['klip'], max(0.0, c0)
    return None, None


def sestav(projekt, nahled=False):
    from .strih import build
    import soundfile as sf
    projekt = pathlib.Path(projekt)
    an = jload(projekt / 'analyza.json'); spec = jload(projekt / 'strih.json')
    typ = {z['soubor']: z['typ'] for z in an['zvuky']}
    # 1) zvuk: kompletní + oddělené stopy pro Davida (neupravené, původní formát)
    out, sr, subtype, tl, tmap = build(spec, projekt)
    st = subtype if subtype in ('PCM_16', 'PCM_24', 'PCM_32', 'FLOAT') else 'PCM_24'
    sf.write(projekt / 'hlas_provizorni.wav', out, sr, subtype=st)
    for t in ('NAT', 'VO'):
        maska = {p for p, k in typ.items() if k == t}
        o, *_ = build(spec, projekt, maska=maska)
        sf.write(projekt / f'hlas_{t}.wav', o, sr, subtype=st)
    from .strih import map_words
    tl['slova'] = map_words([z['prepis'] for z in an['zvuky']], tmap)
    jsave(tl, projekt / 'timeline.json')
    # 2) obraz: kamera pro NAT úseky, černá pro VO (grafika přes ni)
    W, H = cfg()['video']['long']; fps = cfg()['video']['fps']
    if nahled:
        W, H = 960, 540
    parts = []
    tmpd = pathlib.Path(tempfile.mkdtemp(prefix='zaklad_'))
    for i, s in enumerate(tl['segmenty']):
        L = s['t1'] - s['t0']
        if L <= 0.001:
            continue
        p = tmpd / f'{i:04d}.mp4'
        klip, c0 = (None, None)
        if s['s0'] is not None and typ.get(s['zdroj']) == 'NAT':
            klip, c0 = _klip_pro(an['sync'], s['zdroj'], s['s0'], L)
        vf = f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={fps},format=yuv420p'
        if klip:
            run([ffmpeg(), '-v', 'error', '-y', '-ss', f'{c0:.3f}', '-i', klip, '-t', f'{L:.3f}', '-an', '-vf', vf, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', str(p)])
        else:
            run([ffmpeg(), '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=black:s={W}x{H}:r={fps}', '-t', f'{L:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', str(p)])
        parts.append(p)
    lst = tmpd / 'parts.txt'
    lst.write_text(''.join(f"file '{p.as_posix()}'\n" for p in parts), encoding='utf-8')
    zaklad = projekt / ('zaklad_nahled.mp4' if nahled else 'zaklad.mp4')
    run([ffmpeg(), '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy', str(zaklad)])
    print('→', zaklad, '+ hlas_NAT.wav, hlas_VO.wav, timeline.json')
    return zaklad


def slozit(projekt, nahled=False):
    """Základ (kamera) + průhledná grafika + provizorní zvuk → video."""
    from .engine.render import frames
    import shutil
    projekt = pathlib.Path(projekt)
    html = projekt / 'grafika.html'
    meta = json.loads(html.with_suffix('.json').read_text(encoding='utf-8'))
    fps = cfg()['video']['fps'] / (2 if nahled else 1)
    tmp = pathlib.Path(tempfile.mkdtemp(prefix='ovl_'))
    lst = frames(html, tmp, fps, meta['delka'], alpha=True, scale=0.5 if nahled else 1.0)
    zaklad = projekt / ('zaklad_nahled.mp4' if nahled else 'zaklad.mp4')
    out = projekt / ('nahled.mp4' if nahled else 'video_final.mp4')
    venc = ['-c:v', 'h264_nvenc', '-preset', 'p5', '-cq', '19', '-b:v', '0'] if has_nvenc() else ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18']
    run([ffmpeg(), '-v', 'error', '-y', '-i', str(zaklad), '-f', 'concat', '-safe', '0', '-i', str(lst), '-i', str(projekt / 'hlas_provizorni.wav'),
         '-filter_complex', f'[1:v]fps={cfg()["video"]["fps"]},format=rgba[o];[0:v][o]overlay=0:0:shortest=1,format=yuv420p[v]',
         '-map', '[v]', '-map', '2:a'] + venc + ['-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart', str(out)])
    shutil.rmtree(tmp, ignore_errors=True)
    print('→', out)


def main():
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest='cmd')
    a1 = sub.add_parser('analyza'); a1.add_argument('vstup'); a1.add_argument('--projekt', required=True)
    a2 = sub.add_parser('sestav'); a2.add_argument('--projekt', required=True); a2.add_argument('--nahled', action='store_true')
    a3 = sub.add_parser('slozit'); a3.add_argument('--projekt', required=True); a3.add_argument('--nahled', action='store_true')
    a = ap.parse_args()
    if a.cmd == 'analyza':
        analyza(a.vstup, a.projekt)
    elif a.cmd == 'sestav':
        sestav(a.projekt, a.nahled)
    elif a.cmd == 'slozit':
        slozit(a.projekt, a.nahled)


if __name__ == '__main__':
    main()
