"""Série „Vysvětleno za 5 minut“: úvodní dlaždice, zoom do formátu, po sekci zpět na mřížku a do dalšího.

    from ucebna.engine.serie import Mrizka
    M = Mrizka(S, [('WAV', html_dlazdice), ('MP3', ...), ...])   # html_dlazdice = vnitřek dlaždice (meme varianta)
    M.prechody([('WAV', 0.0), ('MP3', X_mp3), ...])               # X = konec předchozí sekce (čas v sekundách)
    M.souhrn(t_od, t_do, [('WAV','střih', t), ...])                # shrnutí: celá mřížka + použití pod dlaždicemi
    S.shot(M.vstup('MP3'), ...)  # první záběr sekce začni v M.vstup(nazev) a nadpis dej přes M.nadpis(nazev)

Časování přechodu (ověřeno na Zvukových formátech):
    X: grafika sekce končí → +0.12 dlaždice naskočí → +0.7 oddálení na mřížku → +0.85 zoom do další (0.55 s)
    → +1.7 nadpis vyjede z popisku nahoru. Mezi sekcemi nech v hlasu ~1.1 s pauzu (strih: "blok": true, mezera_blok 1.1).
"""
import json

TW, TH = 260, 290
ZS = 2.0


class Mrizka:
    def __init__(self, scena, polozky, nadpis_y=60):
        self.S = scena
        self.pol = polozky
        n = len(polozky)
        rows = [polozky[i:i + 4] for i in range(0, n, 4)]
        self.pos = {}
        ys = [250, 700] if len(rows) == 2 else [470] if len(rows) == 1 else [200, 560, 920]
        for r, row in enumerate(rows):
            k = len(row)
            for i, (nm, _) in enumerate(row):
                self.pos[nm] = (960 + (i - (k - 1) / 2) * 400, ys[r])
        self.cam = []
        self.nadpis_y = nadpis_y
        h = ''
        for nm, inner in polozky:
            x, y = self.pos[nm]
            h += (f'<div style="position:absolute;left:{x - TW / 2}px;top:{y - TH / 2}px;width:{TW}px;height:{TH}px;overflow:hidden;background:#0b0d0a">{inner}</div>'
                  f'<div class="title" style="position:absolute;left:{x - 200}px;width:400px;top:{y + TH / 2 + 8}px;font-size:74px;text-align:center">{nm}</div>')
        self.html = h
        scena.els.insert(0, '<div id="grid" style="position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:0 0;display:none">' + h + '</div>')
        self.vstupy = {}

    def _f(self, nm):
        x, y = self.pos[nm]; return (x, y + 95, ZS)

    OV = (960, 540, 1.0)

    def _kf(self, t, f, op):
        self.cam.append((round(t, 3), f[0], f[1], f[2], op))

    def _enter(self, tz, nm):
        self._kf(tz, self.OV, 1); self._kf(tz + 0.55, self._f(nm), 1); self._kf(tz + 0.85, self._f(nm), 1); self._kf(tz + 0.97, self._f(nm), 0)
        self.vstupy[nm] = tz + 0.85

    def _leave(self, x, nm):
        self._kf(x, self._f(nm), 0); self._kf(x + 0.12, self._f(nm), 1); self._kf(x + 0.2, self._f(nm), 1); self._kf(x + 0.7, self.OV, 1)

    def prechody(self, sekce, z_prehledu=()):
        """sekce = [(nazev, X)], X = čas konce předchozí sekce (pro první 0). z_prehledu = názvy, do kterých se jde
        z přehledu (předchozí sekce nebyla dlaždice, např. po výzvě k odběru)."""
        for i, (nm, x) in enumerate(sekce):
            if i == 0:
                self._kf(0, self.OV, 1); self._enter(0.15, nm)
            elif nm in z_prehledu:
                self._kf(x, self.OV, 0); self._kf(x + 0.15, self.OV, 1); self._enter(x + 0.85, nm)
            else:
                self._leave(x, sekce[i - 1][0]); self._enter(x + 0.85, nm)

    def vstup(self, nm):
        """Čas, kdy začíná první záběr sekce (nadpis vyjíždí z popisku dlaždice)."""
        return self.vstupy[nm]

    def nadpis(self, nm, podnadpis=None):
        """Prvky nadpisu sekce pro první shot (nadpis vyjede z místa popisku dlaždice)."""
        ry = 540 + (TH / 2 + 8 - 95) * ZS - self.nadpis_y   # pozice popisku v zoomu → nahoru
        items = [(960, self.nadpis_y, f'<div class="title" data-ry="{ry:.0f}">{nm}</div>', 'rise', 0, {'anchor': 't', 'dur': 0.5})]
        if podnadpis:
            items.append((960, self.nadpis_y + 175, f'<div class="chalk">{podnadpis}</div>', 'fade', 0.5, {'anchor': 't'}))
        return items

    def souhrn(self, t0, t1, pouziti):
        """Celá mřížka jako shrnutí; pod dlaždice naskakuje použití. pouziti = [(nazev, text, cas)]."""
        self._kf(t0, self.OV, 0); self._kf(t0 + 0.3, self.OV, 1); self._kf(t1 - 0.01, self.OV, 1); self._kf(t1, self.OV, 0)
        for nm, txt, t in pouziti:
            x, y = self.pos[nm]
            self.S.add(t, t1, x, y + TH / 2 + 125, f'<div class="lab" style="font-size:50px">{txt}</div>', a='up')

    def zavri(self):
        """Zapíše kameru do JS. Volat před S.uloz()."""
        self.cam.sort(key=lambda k: k[0])
        self.S.raw_js("window.CAM=" + json.dumps(self.cam) + r""";
window.renderGrid=function(t){const g=document.getElementById('grid'); const C=window.CAM;
  let i=-1; for(let k=0;k<C.length;k++){ if(C[k][0]<=t) i=k; }
  if(i<0){g.style.display='none';return 'g0'}
  let f; if(i===C.length-1) f=C[i]; else { const a=C[i], b=C[i+1]; let q=(t-a[0])/Math.max(1e-6,b[0]-a[0]); q=q<.5?4*q*q*q:1-Math.pow(-2*q+2,3)/2;
    f=a.map((v,j)=>j===0?t:v+(b[j]-v)*q); }
  const [_,fx,fy,s,op]=f; if(op<=0.001){g.style.display='none';return 'g0'}
  g.style.display='block'; g.style.opacity=op; g.style.transform=`translate(${960-fx*s}px,${540-fy*s}px) scale(${s})`;
  return 'g'+fx.toFixed(1)+','+fy.toFixed(1)+','+s.toFixed(3)+','+op.toFixed(2);}""")


def dlazdice_img(path, extra='width:100%;height:100%;object-fit:cover'):
    import pathlib
    return f'<img src="{pathlib.Path(path).as_uri()}" style="{extra}">'
