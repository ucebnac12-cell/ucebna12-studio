"""Syntetizované zvukové efekty Učebny č.12 (žádné cizí samply). Knihovna roste: nový efekt = nová funkce
+ záznam v KNIHOVNA. Vygenerované WAV se kešují do H:/Ucebna/Assets/sfx/.

  python -m ucebna.sfx efekty.json --delka 34.2 --out sfx.wav
efekty.json: [{"t": 1.30, "efekt": "powerdown", "hlasitost": 0.5}, {"t": 7.1, "efekt": "whoosh"}, ...]

Kdy co (osvědčené):
  whoosh   – přechod mezi záběry (0.18 s před změnou)      pop      – prvek/číslo naskočí
  buzz     – chyba, „NE“, přeškrtnutí                        ding     – úspěch, ✓, objevení správné hodnoty
  powerdown– vypnutí, zhasnutí                              drop     – klesající hodnota (ručička, napětí)
  ice      – mráz, sněhová vločka                            slowdown – zpomalení
  rustle   – zasunutí do kapsy, šustnutí                     tick     – cvaknutí, rytmus blikání
  shutter  – spoušť foťáku, nastavení                        jingle   – vánoční rolničky
  hum      – síťový brum 50 Hz / elektřina
"""
import argparse, json
import numpy as np, soundfile as sf

SR = 48000
rng = np.random.default_rng(7)


def env(n, a=0.005, r=0.1):
    e = np.ones(n); A = max(1, int(a * SR)); R = max(1, min(n, int(r * SR)))
    e[:A] = np.linspace(0, 1, A); e[-R:] *= np.linspace(1, 0, R) ** 2
    return e


def lp(x, k):
    y = np.empty_like(x); s = 0.0
    for i, v in enumerate(x):
        s += k * (v - s); y[i] = s
    return y


def sweep(f, t):
    return np.sin(2 * np.pi * np.cumsum(f) / SR)


def whoosh(dur=0.45):
    n = int(dur * SR); w = rng.standard_normal(n); t = np.linspace(0, 1, n)
    k = 0.02 + 0.25 * np.sin(np.pi * t) ** 2; y = np.empty(n); s = 0.0
    for i in range(n):
        s += k[i] * (w[i] - s); y[i] = s
    return y * np.sin(np.pi * t) ** 1.5 * 3


def pop():
    n = int(0.09 * SR); t = np.arange(n) / SR
    return sweep(900 * np.exp(-t * 30) + 300, t) * np.exp(-t * 45)


def powerdown(dur=0.6):
    n = int(dur * SR); t = np.arange(n) / SR; f = 700 * np.exp(-t * 5) + 60
    return (sweep(f, t) + 0.3 * sweep(2 * f, t)) * env(n, 0.005, 0.25) * 0.8


def buzz():
    n = int(0.14 * SR); t = np.arange(n) / SR
    x = lp(np.sign(np.sin(2 * np.pi * 150 * t)), 0.15) * env(n, 0.003, 0.03)
    return np.concatenate([x, np.zeros(int(0.06 * SR)), x]) * 0.9


def ding():
    n = int(1.2 * SR); t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in [(1318, 1, 3), (2637, .4, 5), (3951, .2, 7), (1976, .25, 4)])
    return x * env(n, 0.002, 0.3) * 0.7


def ice(dur=0.9):
    n = int(dur * SR); x = np.zeros(n)
    for _ in range(9):
        st = int(rng.uniform(0, 0.6) * SR); m = int(0.25 * SR); tt = np.arange(m) / SR
        g = np.sin(2 * np.pi * rng.uniform(2500, 5200) * tt) * np.exp(-tt * 18); x[st:st + m] += g[:len(x[st:st + m])]
    return x * 0.35


def drop(dur=1.5):
    n = int(dur * SR); t = np.arange(n) / SR
    return sweep(420 * np.exp(-t * 1.2) + 90, t) * env(n, 0.05, 0.3) * 0.35


def slowdown(dur=0.8):
    n = int(dur * SR); t = np.arange(n) / SR
    return sweep(300 * np.exp(-t * 2.5) + 70, t) * env(n, 0.02, 0.3) * 0.35


def rustle(dur=0.8):
    n = int(dur * SR); return lp(rng.standard_normal(n), 0.08) * np.sin(np.pi * np.linspace(0, 1, n)) * 2.2


def tick():
    n = int(0.03 * SR); return rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 200) * 0.6


def shutter():
    n = int(0.12 * SR); x = rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 60)
    return np.concatenate([x, np.zeros(int(0.05 * SR)), x * 0.7]) * 0.7


def jingle(dur=1.0):
    n = int(dur * SR); x = np.zeros(n)
    for _ in range(10):
        st = int(rng.uniform(0, 0.5) * SR); m = int(0.35 * SR); tt = np.arange(m) / SR; f = rng.uniform(3000, 6500)
        g = (np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 1.47 * tt)) * np.exp(-tt * 14); x[st:st + m] += g[:len(x[st:st + m])]
    return x * 0.3


def hum(dur=1.6):
    n = int(dur * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 100 * t) + 0.4 * np.sin(2 * np.pi * 200 * t) + 0.2 * np.sin(2 * np.pi * 300 * t)) * env(n, 0.15, 0.5) * 0.35


KNIHOVNA = {f.__name__: f for f in [whoosh, pop, powerdown, buzz, ding, ice, drop, slowdown, rustle, tick, shutter, jingle, hum]}
VYCHOZI_HLASITOST = {'whoosh': 0.22, 'pop': 0.35, 'powerdown': 0.5, 'buzz': 0.22, 'ding': 0.3, 'ice': 0.55, 'drop': 0.55,
                     'slowdown': 0.5, 'rustle': 0.5, 'tick': 0.25, 'shutter': 0.45, 'jingle': 0.5, 'hum': 0.45}


def stopa(efekty, delka):
    N = int(delka * SR) + SR; out = np.zeros(N)
    for e in efekty:
        x = KNIHOVNA[e['efekt']](**e.get('param', {}))
        g = e.get('hlasitost', VYCHOZI_HLASITOST[e['efekt']])
        i = max(0, int(e['t'] * SR)); m = min(len(x), N - i)
        out[i:i + m] += x[:m] * g
    out = out[:int(delka * SR)]
    pk = np.abs(out).max() + 1e-9
    out = out / pk * 10 ** (-10 / 20)       # normalizace na −10 dBFS špičku (pod hlasem)
    return np.stack([out, out], 1).astype('float32')


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('efekty'); ap.add_argument('--delka', type=float, required=True); ap.add_argument('--out', required=True)
    a = ap.parse_args()
    sf.write(a.out, stopa(json.load(open(a.efekty, encoding='utf-8')), a.delka), SR, subtype='FLOAT')
    print('→', a.out)


if __name__ == '__main__':
    main()
