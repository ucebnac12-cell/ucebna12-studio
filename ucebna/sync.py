"""Synchronizace klipů z Canonu se zvukem ze Zoomu podle zvuku z kamery (křížová korelace obálek).

  python -m ucebna.sync <slozka_vstupu> --out sync.json

Výsledek: [{klip, zoom, offset, skore, delka}] kde čas_v_zoomu = čas_v_klipu + offset.
skore < 4 = nejisté → agent má upozornit Honzu.
"""
import argparse, pathlib, subprocess, tempfile, sys
import numpy as np, soundfile as sf
from .config import ffmpeg, jsave

SR = 4000      # obálka – stačí, je rychlá


def env(path):
    tmp = tempfile.NamedTemporaryFile(suffix='.wav', delete=False).name
    subprocess.run([ffmpeg(), '-v', 'error', '-y', '-i', str(path), '-vn', '-ac', '1', '-ar', str(SR), tmp], check=True)
    x, _ = sf.read(tmp, dtype='float32')
    hop = SR // 100
    n = len(x) // hop
    e = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1))
    e = np.log(e + 1e-4)
    return (e - e.mean()) / (e.std() + 1e-9)          # 100 Hz obálka


def xcorr(a, b):
    """Najde posun b vůči a (v 10 ms krocích)."""
    n = 1 << int(np.ceil(np.log2(len(a) + len(b))))
    c = np.fft.irfft(np.fft.rfft(a, n) * np.conj(np.fft.rfft(b, n)), n)
    c = np.concatenate([c[-(len(b) - 1):], c[:len(a)]])
    k = int(np.argmax(c))
    lag = k - (len(b) - 1)
    peak = c[k]
    skore = (peak - np.median(c)) / (c.std() + 1e-9)
    return lag, skore


def synchronizuj(slozka):
    slozka = pathlib.Path(slozka)
    klipy = sorted([p for p in slozka.iterdir() if p.suffix.lower() in ('.mp4', '.mov')])
    zoomy = sorted([p for p in slozka.iterdir() if p.suffix.lower() == '.wav'])
    Z = {z: env(z) for z in zoomy}
    out = []
    for k in klipy:
        ek = env(k)
        best = None
        for z, ez in Z.items():
            if len(ez) < len(ek) * 0.3:
                continue
            lag, sk = xcorr(ez, ek)
            if best is None or sk > best[2]:
                best = (z, lag, sk)
        if best:
            z, lag, sk = best
            out.append({'klip': str(k), 'zoom': str(z), 'offset': round(lag / 100, 3), 'skore': round(float(sk), 1), 'delka': round(len(ek) / 100, 2)})
            print(f'{k.name} → {z.name}  offset {lag / 100:+.2f} s  skóre {sk:.1f}', file=sys.stderr)
    return out


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('slozka'); ap.add_argument('--out', default='sync.json')
    a = ap.parse_args(); jsave(synchronizuj(a.slozka), a.out); print('→', a.out)


if __name__ == '__main__':
    main()
