"""Scéna = HTML stránka s prvky, které se objevují v čase. Render po snímcích v Chromiu (render.py).

Použití (scenes.py v projektu):
    from ucebna.engine.scena import Scena, lab, big, title, chalk, meme, bar
    from ucebna.engine import ikony as I
    S = Scena('short', paleta='zelena', delka=33.7)
    S.shot(0, 5.2, [(540, 200, title('FLAC'), 'cut'),
                    (540, 800, I.file('FLAC', 300, 380), 'pop', 0.4)])
    S.titulky(slova)          # jen Shorty
    S.uloz('video.html')

Animace prvku (4. položka): pop | fade | up | left | right | grow | rise | cut
Prvek: (x, y, html, animace=pop, zpozdeni=0, {anchor:'c'|'t'|'tl', live:'nazev', dur:0.35})
U Shortu se y > 400 automaticky stlačí (bezpečná zóna – spodek patří UI YouTube).
"""
import json, pathlib
from ..config import FONTS
from .palety import PALETY

ROZMERY = {'long': (1920, 1080), 'short': (1080, 1920)}


def _fonts_css():
    faces = []
    for fam, fn, w in [('Open Sans', 'open-sans', 800), ('Caveat', 'caveat', 600), ('Barlow Condensed', 'barlow-condensed', 500),
                       ('Barlow Condensed', 'barlow-condensed', 600), ('Montserrat', 'montserrat', 900), ('Montserrat', 'montserrat', 700)]:
        for sub in ('latin', 'latin-ext'):
            f = FONTS / f'{fn}-{sub}-{w}-normal.woff2'
            if f.exists():
                faces.append(f"@font-face{{font-family:'{fam}';font-weight:{w};src:url('{f.as_uri()}') format('woff2')}}")
    return '\n'.join(faces)


def css(w, h, p, transparent=False):
    N, G1, G2, A, AG = p['neon'], p['glow1'], p['glow2'], p['akcent'], p['akcent_glow']
    bg = 'transparent' if transparent else p['bg']
    grid = '' if transparent else f"""
#bg{{position:absolute;inset:0;background:
  radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 0%, rgba(0,0,0,.55) 100%),
  linear-gradient({p['grid']} 1.5px, transparent 1.5px) 0 0/77px 77px,
  linear-gradient(90deg, {p['grid']} 1.5px, transparent 1.5px) 0 0/77px 77px, {p['bg']};}}"""
    return f"""{_fonts_css()}
html,body{{margin:0;width:{w}px;height:{h}px;overflow:hidden;background:{bg}}}{grid}
.el{{position:absolute;display:none;transform-origin:50% 50%}}
.title{{font-family:'Open Sans';font-weight:800;color:#fff;font-size:150px;letter-spacing:2px;line-height:1;white-space:nowrap;text-shadow:0 4px 18px rgba(0,0,0,.6)}}
.chalk{{font-family:'Caveat';font-weight:600;color:rgba(255,255,255,.93);font-size:78px;line-height:1.05;white-space:nowrap;filter:url(#chalk)}}
.lab{{font-family:'Barlow Condensed';font-weight:500;color:{N};font-size:58px;letter-spacing:1px;text-transform:uppercase;text-align:center;line-height:1.05;white-space:nowrap;text-shadow:0 0 6px {G1},0 0 22px {G2}}}
.big{{font-family:'Barlow Condensed';font-weight:600;color:{N};font-size:150px;line-height:1;text-align:center;white-space:nowrap;font-variant-numeric:tabular-nums;text-shadow:0 0 8px {G1},0 0 30px {G1},0 0 60px {G2}}}
.keep{{text-transform:none}}
.white{{color:#fff;text-shadow:0 0 6px rgba(255,255,255,.4)}}
.red{{color:{A}!important;text-shadow:0 0 6px {AG},0 0 22px {AG}!important}}
svg.n{{overflow:visible}}
svg.n *{{fill:none;stroke:{N};stroke-width:7;stroke-linecap:round;stroke-linejoin:round}}
svg.n .fill{{fill:{N};stroke:none}}
svg.n .thin{{stroke-width:4}}
svg.n .red{{stroke:{A}}}
svg.n .redfill{{fill:{A};stroke:none}}
svg.n .white{{stroke:#fff}}
.glow{{filter:drop-shadow(0 0 5px {G1}) drop-shadow(0 0 16px {G1}) drop-shadow(0 0 34px {G2})}}
.frame{{border:6px solid {N};border-radius:22px;box-shadow:0 0 10px {G1},0 0 30px {G2},inset 0 0 18px {G2};background:rgba(10,30,15,.35)}}
.meme{{border:6px solid {N};border-radius:14px;box-shadow:0 0 12px {G1},0 0 36px {G2};overflow:hidden;background:transparent}}
.meme img{{display:block;width:100%;height:100%;object-fit:cover}}
.bar{{height:56px;border:5px solid {N};border-radius:14px;box-shadow:0 0 10px {G1},0 0 26px {G2};position:relative;overflow:hidden}}
.bar>i{{position:absolute;left:6px;top:6px;bottom:6px;border-radius:7px;background:linear-gradient(90deg,{G1},{N});box-shadow:0 0 14px {N}}}
.bar.red{{border-color:{A};box-shadow:0 0 10px {AG}}}
.bar.red>i{{background:linear-gradient(90deg,{AG},{A});box-shadow:0 0 14px {A}}}
#cap{{position:absolute;left:60px;right:60px;text-align:center;font-family:'Montserrat';font-weight:900;font-size:78px;line-height:1.1;color:#fff;
  -webkit-text-stroke:10px #000;paint-order:stroke fill;text-transform:uppercase;display:none}}
#cap b{{color:{N};-webkit-text-stroke:10px #000}}
"""


JS = r"""
const E=[...document.querySelectorAll('.el')].map(d=>({d,i:+d.dataset.i,o:+d.dataset.o,a:d.dataset.a||'pop',dur:+(d.dataset.dur||0.35),
  base:d.dataset.base||'', paths:[...d.querySelectorAll('[data-draw]')], bars:[...d.querySelectorAll('.bar>i')], cnt:[...d.querySelectorAll('[data-cnt]')]}));
E.forEach(e=>{e.paths.forEach(p=>{p.setAttribute('pathLength',1);p.style.strokeDasharray='1 1'})});
function ease(x){return 1-Math.pow(1-x,3)}
function back(x){const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)}
function fe(d,k){return d.dataset[k]!==undefined?d.dataset[k]:(d.firstElementChild?d.firstElementChild.dataset[k]:undefined)}
window.render=function(t){
  const key=[];
  for(const e of E){
    if(t<e.i||t>=e.o){e.d.style.display='none';continue}
    e.d.style.display='block';
    const lt=t-e.i; let p=Math.min(1,lt/e.dur); const pe=ease(p); let tr=e.base, op=1;
    if(e.a==='pop'){tr+=` scale(${0.6+0.4*back(p)})`; op=Math.min(1,p*2.2)}
    else if(e.a==='fade'){op=pe}
    else if(e.a==='up'){tr+=` translateY(${(1-pe)*60}px)`; op=pe}
    else if(e.a==='left'){tr+=` translateX(${(1-pe)*-120}px)`; op=pe}
    else if(e.a==='right'){tr+=` translateX(${(1-pe)*120}px)`; op=pe}
    else if(e.a==='grow'){tr+=` scale(${0.2+0.8*back(p)})`; op=Math.min(1,p*3)}
    else if(e.a==='rise'){const q=ease(Math.min(1,lt/0.5)); tr+=` translateY(${(1-q)*(+e.d.dataset.ry||600)}px)`; p=Math.min(1,lt/0.5)}
    else if(e.a==='cut'){p=1}
    e.d.style.transform=tr; e.d.style.opacity=op;
    let pd=1; e.paths.forEach(pa=>{const q=Math.max(0,Math.min(1,(lt-(+pa.dataset.draw||0))/0.7)); pa.style.strokeDashoffset=1-ease(q); pd=Math.min(pd,q)});
    let pb=1; e.bars.forEach(b=>{const q=Math.max(0,Math.min(1,(lt-(+(b.dataset.dl||0.2)))/(+(b.dataset.t||0.9)))); b.style.width=`calc(${ease(q)*(+b.dataset.w)}% - 12px)`; pb=Math.min(pb,q)});
    let pc=1; e.cnt.forEach(c=>{const [a,b,dec,suf]=c.dataset.cnt.split('|'); const q=Math.max(0,Math.min(1,(lt-(+(c.dataset.dl||0.1)))/0.9));
      const v=(+a)+((+b)-(+a))*ease(q); c.textContent=(+dec?v.toFixed(+dec).replace('.',','):Math.round(v).toLocaleString('cs-CZ'))+(suf||''); pc=Math.min(pc,q)});
    const live=e.d.dataset.live;
    if(live && window['live_'+live]) window['live_'+live](e.d,lt);
    key.push(e.d.id+((p<1||pd<1||pb<1||pc<1||live)?':'+lt.toFixed(3):''));
  }
  if(window.renderGrid) key.push(window.renderGrid(t));
  if(window.renderCap) key.push(window.renderCap(t));
  return key.join(',');
}
"""

LIVE_JS = r"""
// ---- knihovna živých animací (data-live="nazev") ----
window.live_spin=function(d,lt){const s=d.querySelector('svg'); if(s) s.style.transform=`rotate(${lt*200}deg)`;}
window.live_squeeze=function(d,lt){const im=d.querySelector('img'); let s; if(lt<0.5) s=1-0.62*(lt/0.5); else if(lt<1.3) s=0.38; else if(lt<1.8) s=0.38+0.62*((lt-1.3)/0.5); else s=1; im.style.transform=`scaleX(${s})`;}
window.live_slices=function(d,lt){d.querySelectorAll('.sl').forEach((s,i)=>{const q=Math.max(0,Math.min(1,(lt-0.08*i)/0.25)); s.style.transform=`translateX(${(1-q)*900}px)`; s.style.opacity=q});}
window.live_type=function(d,lt){d.querySelectorAll('.ty').forEach((s,i)=>{s.style.opacity=lt>0.15+i*0.55?1:0});}
window.live_click=function(d,lt){const c=d.querySelector('.cur'), b=d.querySelector('.btn'); const q=Math.max(0,Math.min(1,(lt-0.3)/0.7));
  c.style.transform=`translate(${(1-q)*260}px,${(1-q)*180}px)`; const on=lt>1.1; b.classList.toggle('on',on); b.textContent=on?'ODEBÍRÁTE ✓':'ODEBÍRAT';}
"""

SVGDEFS = """<svg width="0" height="0" style="position:absolute"><defs><filter id="chalk"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" result="n"/>
<feColorMatrix in="n" type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 -1.6 1.25" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in"/></filter></defs></svg>"""


class Scena:
    def __init__(self, typ='long', paleta='zelena', delka=None, transparent=False):
        self.typ = typ
        self.w, self.h = ROZMERY[typ]
        self.p = PALETY[paleta] if isinstance(paleta, str) else paleta
        self.transparent = transparent
        self.delka = delka
        self.els, self.n, self.js = [], 0, LIVE_JS
        self.cap = None

    # ---- prvky ----
    def add(self, t0, t1, x, y, html, a='pop', anchor='c', dur=0.35, live=None, style='', **_):
        self.n += 1
        base = {'c': 'translate(-50%,-50%)', 't': 'translate(-50%,0)', 'tl': ''}[anchor]
        lv = f' data-live="{live}"' if live else ''
        self.els.append(f'<div id="e{self.n}" class="el" data-i="{t0:.3f}" data-o="{t1:.3f}" data-a="{a}" data-dur="{dur}" '
                        f'data-base="{base}"{lv} style="left:{x}px;top:{y}px;{style}">{html}</div>')

    def shot(self, t0, t1, items, safe=None):
        """Skupina prvků od t0 do t1. U Shortu se y stlačí do bezpečné zóny (safe=False vypne)."""
        if safe is None:
            safe = self.typ == 'short'
        for it in items:
            x, y, h = it[0], it[1], it[2]
            a = it[3] if len(it) > 3 else 'pop'
            dl = it[4] if len(it) > 4 else 0
            kw = dict(it[5]) if len(it) > 5 else {}
            if safe and y > 400:
                y = 400 + (y - 400) * 0.82
            self.add(max(t0, t0 + dl), t1, x, y, h, a=a, **kw)

    def raw_js(self, js):
        self.js += '\n' + js

    # ---- titulky (Shorty) ----
    def titulky(self, slova, y=1330, max_slov=3, max_znaku=18, od=0, do=None):
        """Vypálené titulky po 1–3 slovech, aktuální slovo v barvě neonu. slova = [{'w','s','e'}] z timeline."""
        chunks, cur = [], []
        for w in slova:
            if do is not None and w['s'] >= do:
                break
            if w['s'] < od:
                continue
            txt = ' '.join(x['w'] for x in cur + [w])
            gap = cur and w['s'] - cur[-1]['e'] > 0.35
            if cur and (len(cur) >= max_slov or len(txt) > max_znaku or gap or cur[-1]['w'][-1:] in '.,?!:'):
                chunks.append(cur); cur = []
            cur.append(w)
        if cur:
            chunks.append(cur)
        data = [{'s': c[0]['s'], 'e': max(c[-1]['e'] + 0.15, c[0]['s'] + 0.4),
                 'w': [[x['w'].strip(',.'), x['s']] for x in c]} for c in chunks]
        for i in range(len(data) - 1):
            data[i]['e'] = min(data[i]['e'], data[i + 1]['s'])
        self.cap = {'y': y, 'data': data}

    # ---- výstup ----
    def html(self):
        cap_html = ''
        if self.cap:
            cap_html = f'<div id="cap" style="top:{self.cap["y"]}px"></div>'
            self.js += "\nwindow.CAP=" + json.dumps(self.cap['data'], ensure_ascii=False) + r""";
window.renderCap=function(t){const el=document.getElementById('cap'); const c=CAP.find(c=>t>=c.s&&t<c.e);
 if(!c){el.style.display='none';return 'c-'} el.style.display='block'; let k=-1; c.w.forEach((w,i)=>{if(t>=w[1])k=i});
 el.innerHTML=c.w.map((w,i)=>i===k?`<b>${w[0]}</b>`:w[0]).join(' '); return 'c'+c.s+'_'+k;}"""
        bg = '' if self.transparent else '<div id="bg"></div>'
        return (f'<!doctype html><html><head><meta charset="utf-8"><style>{css(self.w, self.h, self.p, self.transparent)}</style></head><body>'
                f'{SVGDEFS}{bg}' + '\n'.join(self.els) + cap_html + f'<script>{self.js}\n{JS}</script></body></html>')

    def uloz(self, path, delka=None):
        path = pathlib.Path(path)
        path.write_text(self.html(), encoding='utf-8')
        meta = {'typ': self.typ, 'w': self.w, 'h': self.h, 'delka': delka or self.delka, 'transparent': self.transparent}
        path.with_suffix('.json').write_text(json.dumps(meta), encoding='utf-8')
        return path


# ---- pomocné funkce pro HTML prvky ----
def lab(t, size=58, cls='', keep=False):
    return f'<div class="lab {cls}{" keep" if keep else ""}" style="font-size:{size}px">{t}</div>'


def big(t, size=150, cls=''):
    return f'<div class="big {cls}" style="font-size:{size}px">{t}</div>'


def title(t, size=150, ry=None):
    r = f' data-ry="{ry}"' if ry else ''
    return f'<div class="title"{r} style="font-size:{size}px;text-align:center">{t}</div>'


def chalk(t, size=78):
    return f'<div class="chalk" style="font-size:{size}px">{t}</div>'


def meme(path, w, h, extra=''):
    uri = pathlib.Path(path).as_uri()
    return f'<div class="meme" style="width:{w}px;height:{h}px"><img src="{uri}" style="{extra}"></div>'


def bar(w, pct, red=False, dl=0.2, dur=0.9):
    return f'<div class="bar{" red" if red else ""}" style="width:{w}px"><i data-w="{pct}" data-dl="{dl}" data-t="{dur}"></i></div>'


def counter(od, do, suf='', dec=0, size=150, cls=''):
    return (f'<div class="big {cls}" style="font-size:{size}px"><span data-cnt="{od}|{do}|{dec}|{suf}" '
            f'style="display:inline-block;min-width:{len(str(do)) + len(suf) * 0.6:.1f}em">{do}{suf}</span></div>')
