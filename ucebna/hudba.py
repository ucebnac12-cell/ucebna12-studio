"""Podkladová hudba pro Shorty – „podpis“ Učebny č.12 (verze v1, experimentátor ji ladí).

Charakter: zvídavý, technický, klidný puls. ŽÁDNÉ pizzicato. Měkký syntezátorový pad (Am–F–C–G),
arpeggio z „pípajících“ sinusovek (jako elektronika/měřicí přístroj), jemný kick + hi-hat, 96 BPM.
Deterministické (stejný seed) → každý Short zní jako kanál.

  python -m ucebna.hudba --delka 40 --out hudba.wav [--verze v1]
Hotová smyčka se kešuje do H:/Ucebna/Assets/music/podpis_<verze>.wav a jen se ořízne/zacyklí.
"""
import argparse
import numpy as np, soundfile as sf
from .config import cesta

SR = 48000
BPM = 96
BEAT = 60 / BPM


def _note(m):
    return 440 * 2 ** ((m - 69) / 12)


def _pad(freqs, dur):
    n = int(dur * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for f in freqs:
        for det in (-0.12, 0.0, 0.11):
            ff = f * 2 ** (det / 12)
            x += np.sin(2 * np.pi * ff * t) * 0.5 + 0.18 * np.sin(4 * np.pi * ff * t + 0.3)
    a = int(0.4 * SR); r = int(0.6 * SR)
    e = np.ones(n); e[:a] = np.linspace(0, 1, a); e[-r:] = np.linspace(1, 0, r)
    return x * e / (len(freqs) * 3)


def _blip(f, dur=0.16):
    n = int(dur * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t)) * np.exp(-t * 22)


def _kick():
    n = int(0.35 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(120 * np.exp(-t * 18) + 45) / SR) * np.exp(-t * 9)


def _hat(rng):
    n = int(0.05 * SR); return rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 90) * 0.25


def smycka(verze='v1', takty=8):
    rng = np.random.default_rng(12)
    chords = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]       # Am F C G
    bar = 4 * BEAT
    L = int(takty * bar * SR) + SR
    pad, arp, drums = np.zeros(L), np.zeros(L), np.zeros(L)
    for b in range(takty):
        ch = chords[b % 4]; s = int(b * bar * SR)
        p = _pad([_note(m) for m in ch], bar + 0.6); pad[s:s + len(p)] += p[:L - s]
        pattern = [0, 2, 1, 2, 0, 2, 1, 2] if b % 2 == 0 else [0, 1, 2, 1, 0, 2, 1, 2]
        for k, idx in enumerate(pattern):
            i = s + int(k * BEAT / 2 * SR); x = _blip(_note(ch[idx] + 12))
            arp[i:i + len(x)] += x[:L - i] * (0.9 if k % 2 == 0 else 0.6)
        for k in range(4):
            i = s + int(k * BEAT * SR)
            if k in (0, 2):
                x = _kick(); drums[i:i + len(x)] += x[:L - i] * 0.8
            for h in (0, 0.5):
                j = i + int(h * BEAT * SR); x = _hat(rng); drums[j:j + len(x)] += x[:L - j]
    # sidechain: pad ustoupí na každý kick
    side = np.ones(L)
    for b in range(takty * 2):
        i = int(b * 2 * BEAT * SR); n = int(0.3 * SR); side[i:i + n] = np.minimum(side[i:i + n], 0.55 + 0.45 * np.linspace(0, 1, n))
    mix = pad * side * 0.55 + arp * 0.22 + drums * 0.35
    mix = mix[:int(takty * bar * SR)]
    stereo = np.stack([mix, np.roll(mix, int(0.012 * SR)) * 0.96], 1)
    return (stereo / (np.abs(stereo).max() + 1e-9) * 0.7).astype('float32')


def podklad(delka, verze='v1'):
    cache = cesta('assets') / 'music' / f'podpis_{verze}.wav'
    if cache.exists():
        loop, _ = sf.read(str(cache), dtype='float32', always_2d=True)
    else:
        loop = smycka(verze); cache.parent.mkdir(parents=True, exist_ok=True); sf.write(str(cache), loop, SR, subtype='FLOAT')
    n = int(delka * SR); reps = n // len(loop) + 1
    x = np.tile(loop, (reps, 1))[:n]
    f = int(1.0 * SR); x[-f:] *= np.linspace(1, 0, f)[:, None]; x[:int(0.3 * SR)] *= np.linspace(0, 1, int(0.3 * SR))[:, None]
    return x


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--delka', type=float, required=True); ap.add_argument('--out', required=True); ap.add_argument('--verze', default='v1')
    a = ap.parse_args(); sf.write(a.out, podklad(a.delka, a.verze), SR, subtype='FLOAT'); print('→', a.out)


if __name__ == '__main__':
    main()
