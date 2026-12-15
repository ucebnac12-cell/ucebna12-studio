"""Střih hlasu: vybrané úseky z nahrávek → jedna stopa. Spoje VŽDY uprostřed pauz (žádné ořezávání slov,
žádné digitální ticho). Výstup ve stejném formátu jako zdroj (pro zvukaře) + časová osa pro grafiku.

  python -m ucebna.strih strih.json --out hlas.wav --timeline timeline.json [--prepis X.prepis.json ...]

strih.json (píše agent):
{
  "zdroj": "H:/Ucebna/Vstup/projekt/ZOOM0001.WAV",      # výchozí zdroj
  "mezera": 0.26, "mezera_blok": 0.6, "uvod": 0.25, "zaver": 0.35,
  "useky": [
    {"od": 14.0, "do": 29.1},                           # věta/odstavec (poslední povedený pokus)
    {"od": 50.3, "do": 59.3, "blok": true},             # nový blok → delší pauza (přechod sekcí)
    {"od": 89.4, "do": 94.785, "konec_slovem": true},   # řez přesně na konci slova (smyčka Shortu)
    {"zdroj": "…/ZOOM0002.WAV", "od": 3.1, "do": 9.8}   # jiný soubor
  ]
}
"""
import argparse, pathlib, sys
import numpy as np, soundfile as sf
from .config import jload, jsave

XF = 0.03          # crossfade na spoji (uprostřed pauzy)


class Zdroj:
    def __init__(self, path):
        self.path = str(path)
        self.info = sf.info(self.path)
        self.sr = self.info.samplerate
        x, _ = sf.read(self.path, dtype='float32', always_2d=True)
        self.x = x
        mono = x.mean(1)
        hop = self.sr // 100                                    # 10 ms
        n = len(mono) // hop
        rms = np.sqrt((mono[:n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-12
        self.db = 20 * np.log10(rms)
        floor = np.percentile(self.db, 10)
        top = np.percentile(self.db, 97)
        self.thr = max(floor + 18, top - 42)                      # adaptivní práh řeči
        self.dur = len(mono) / self.sr

    def speech(self, a, b):
        """Řečové jednotky (energie) v úseku [a,b], sloučené přes pauzy < 0.3 s."""
        i0, i1 = max(0, int(a * 100)), min(len(self.db), int(b * 100))
        sp = self.db[i0:i1] > self.thr
        u, i = [], 0
        while i < len(sp):
            if sp[i]:
                j = i
                while j < len(sp) and sp[j]:
                    j += 1
                u.append([(i0 + i) / 100, (i0 + j) / 100]); i = j
            else:
                i += 1
        m = []
        for r in u:
            if m and r[0] - m[-1][1] < 0.3:
                m[-1][1] = r[1]
            else:
                m.append(r)
        return [r for r in m if r[1] - r[0] > 0.06]

    def free_after(self, t, maxlen=2.0):
        i = int(t * 100) + 2
        j = i
        while j < len(self.db) and j - i < maxlen * 100 and self.db[j] < self.thr:
            j += 1
        return (j - i) / 100 + 0.02

    def free_before(self, t, maxlen=2.0):
        i = int(t * 100) - 2
        j = i
        while j > 0 and i - j < maxlen * 100 and self.db[j] < self.thr:
            j -= 1
        return (i - j) / 100 + 0.02

    def roomtone(self, length):
        """Kousek šumu místnosti z nejtiššího místa (ne digitální nula) – jen nouzově."""
        w = 100
        best, bi = None, 0
        for i in range(0, len(self.db) - w, 10):
            v = self.db[i:i + w]
            if v.min() > self.db.min() + 3 and v.max() < self.thr and (best is None or v.mean() < best):
                best, bi = v.mean(), i
        s = int(bi / 100 * self.sr)
        seg = self.x[s:s + self.sr]
        reps = int(np.ceil(length * self.sr / max(1, len(seg)))) + 1
        return np.tile(seg, (reps, 1))[:int(round(length * self.sr))]


def build(spec, base_dir='.', maska=None):
    """maska = množina cest zdrojů, které se mají v této stopě ozvat (ostatní = ticho; pro oddělené stopy NAT/VO)."""
    zdroje = {}

    def Z(p):
        p = str(pathlib.Path(base_dir, p)) if not pathlib.Path(p).is_absolute() else p
        if p not in zdroje:
            zdroje[p] = Zdroj(p)
        return zdroje[p]

    mez, mez_b = spec.get('mezera', 0.26), spec.get('mezera_blok', 0.6)
    uvod, zaver = spec.get('uvod', 0.25), spec.get('zaver', 0.35)
    units = []          # (zdroj, a, b, blok_start, exact_end)
    for k, u in enumerate(spec['useky']):
        z = Z(u.get('zdroj', spec.get('zdroj')))
        sp = z.speech(u['od'], u['do'])
        if not sp:
            print(f'VAROVÁNÍ: úsek {k} ({u["od"]}–{u["do"]}) neobsahuje řeč', file=sys.stderr)
            continue
        if u.get('konec_slovem'):
            sp[-1][1] = u['do']
        for j, (a, b) in enumerate(sp):
            units.append((z, a, b, j == 0 and (u.get('blok') or k == 0), bool(u.get('konec_slovem')) and j == len(sp) - 1))

    # pieces = (zdroj | None=roomtone, src_start, length, fade_out_exact)
    pieces = []
    z0, a0 = units[0][0], units[0][1]
    lead = min(uvod, z0.free_before(a0, uvod))
    pieces.append([z0, a0 - lead, lead, False])
    if lead < uvod:
        pieces.insert(0, [None, z0, uvod - lead, False])
    for i, (z, a, b, bs, exact) in enumerate(units):
        if i > 0:
            pz, pa, pb, _, pexact = units[i - 1]
            same_cont = (pz is z and 0 <= a - pb)
            nat = (a - pb) if same_cont else 9e9
            g = min(nat, mez_b if bs else mez)
            if same_cont and nat <= g + 1e-6:                     # přirozená pauza je kratší → nech celou
                pieces.append([z, pb, a - pb, False])
            else:
                left = 0.0 if pexact else min(g / 2, pz.free_after(pb))
                right = min(g - left, z.free_before(a))
                if left + right < g - 1e-3 and not pexact:
                    left = min(g - right, pz.free_after(pb))
                if left > 0:
                    pieces.append([pz, pb, left, False])
                if left + right < g - 1e-3:
                    pieces.append([None, z, g - left - right, False])
                if right > 0:
                    pieces.append([z, a - right, right, False])
        pieces.append([z, a, b - a, exact])
    zl, al, bl, _, exl = units[-1]
    if not exl:
        tail = min(zaver, zl.free_after(bl))
        pieces.append([zl, bl, tail, False])

    # sloučit navazující kusy ze stejného zdroje
    merged = []
    for p in pieces:
        if merged and p[0] is not None and merged[-1][0] is p[0] and abs(merged[-1][1] + merged[-1][2] - p[1]) < 1e-6:
            merged[-1][2] += p[2]; merged[-1][3] = p[3]
        else:
            merged.append(list(p))

    ref = units[0][0]
    sr, ch = ref.sr, ref.x.shape[1]
    total = sum(p[2] for p in merged)
    N = int(round(total * sr))
    out = np.zeros((N, ch), dtype='float32')
    xf = int(XF * sr / 2)
    pos = 0
    segs = []
    for k, (z, s0, L, exact) in enumerate(merged):
        n = int(round(L * sr))
        pre = xf if k > 0 else 0
        post = xf if (k < len(merged) - 1 and not exact) else 0
        owner = s0 if z is None else z
        if maska is not None and owner.path not in maska:
            seg = np.zeros((n + pre + post, ch), dtype='float32')
        elif z is None:                                 # roomtone
            src = s0.roomtone(L + 2 * XF)
            seg = src[:n + pre + post]
        else:
            S = int(round(s0 * z.sr)) - pre
            seg = np.zeros((n + pre + post, ch), dtype='float32')
            lo, hi = max(0, S), min(len(z.x), S + len(seg))
            if hi > lo:
                seg[lo - S:hi - S] = z.x[lo:hi][:, :ch]
        env = np.ones(len(seg), dtype='float32')
        if pre:
            env[:2 * pre] = np.sin(np.linspace(0, np.pi / 2, 2 * pre)) ** 2
        if post:
            env[-2 * post:] = np.cos(np.linspace(0, np.pi / 2, 2 * post)) ** 2
        if exact:
            f = int(0.012 * sr); env[-f:] *= np.linspace(1, 0, f)
        A = pos - pre
        B = min(N, A + len(seg))
        cA = max(0, A)
        out[cA:B] += (seg * env[:, None])[cA - A:B - A]
        if z is not None:
            segs.append({'t0': round(pos / sr, 4), 't1': round((pos + n) / sr, 4), 'zdroj': z.path, 's0': round(s0, 4)})
        else:
            segs.append({'t0': round(pos / sr, 4), 't1': round((pos + n) / sr, 4), 'zdroj': s0.path, 's0': None})
        pos += n
    if exl:                                              # ticho za posledním slovem (smyčka Shortu)
        out = np.concatenate([out, np.zeros((int(zaver * sr), ch), dtype='float32')])
        N = len(out)

    def tmap(path, t):
        for s in segs:
            if s['zdroj'] == path and s['s0'] is not None and s['s0'] - 1e-4 <= t <= s['s0'] + (s['t1'] - s['t0']) + 1e-4:
                return round(s['t0'] + t - s['s0'], 3)
        return None

    tl_units = [{'t0': tmap(z.path, a), 't1': tmap(z.path, b), 'blok': bs, 'zdroj': z.path, 'src': [round(a, 3), round(b, 3)]}
                for z, a, b, bs, _ in units]
    return out, sr, ref.info.subtype, {'delka': round(N / sr, 3), 'segmenty': segs, 'jednotky': tl_units}, tmap


def map_words(prepisy, tmap):
    words = []
    for p in prepisy:
        d = jload(p)
        for s in d['segmenty']:
            for w in s['words']:
                a, b = tmap(d['zdroj'], w['s']), tmap(d['zdroj'], w['e'])
                if a is not None and b is not None:
                    words.append({'w': w['w'], 's': a, 'e': b})
    words.sort(key=lambda w: w['s'])
    return words


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('spec'); ap.add_argument('--out', required=True); ap.add_argument('--timeline', required=True)
    ap.add_argument('--prepis', nargs='*', default=[])
    a = ap.parse_args()
    spec = jload(a.spec)
    out, sr, subtype, tl, tmap = build(spec, pathlib.Path(a.spec).parent)
    sf.write(a.out, out, sr, subtype=subtype if subtype in ('PCM_16', 'PCM_24', 'PCM_32', 'FLOAT') else 'PCM_24')
    if a.prepis:
        tl['slova'] = map_words(a.prepis, tmap)
    jsave(tl, a.timeline)
    print(f"hotovo: {tl['delka']} s, {len(tl['jednotky'])} jednotek, {len(tl['segmenty'])} spojů → {a.out}")


if __name__ == '__main__':
    main()
