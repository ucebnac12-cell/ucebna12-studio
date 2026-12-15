"""Neonové čárové ikony (SVG). Každá cesta s data-draw se animovaně dokreslí. Barvu dává CSS palety."""
import math
_UID = [0]


def uid(prefix='g'):
    _UID[0] += 1
    return f'{prefix}{_UID[0]}'

def svg(w, h, vb, body, cls='n glow'):
    return f'<svg class="{cls}" width="{w}" height="{h}" viewBox="{vb}">{body}</svg>'

def wave(w=520, h=300, red=False, d=0):
    c = ' class="red"' if red else ''
    pts = "M40 150 L70 150 L85 90 L100 210 L115 60 L130 240 L145 100 L160 200 L175 80 L190 220 L205 120 L220 180 L235 70 L250 230 L265 110 L280 190 L295 90 L310 210 L325 130 L340 170 L355 100 L370 200 L385 140 L400 160 L415 120 L430 180 L445 150 L480 150"
    return svg(w, h, "0 0 520 300", f'<rect x="10" y="10" width="500" height="280" rx="28" data-draw="{d}"/><path{c} data-draw="{d+0.2}" d="{pts}"/>')

def file(label, w=260, h=330, red=False):
    col = '#ff5a5a' if red else None
    st = f' style="stroke:{col}"' if col else ''
    return (f'<div style="position:relative;width:{w}px;height:{h}px">' +
            svg(w, h, "0 0 260 330", f'<path{st} data-draw="0" d="M20 20 H170 L240 90 V310 H20 Z"/><path{st} data-draw="0.3" d="M170 20 V90 H240"/>') +
            f'<div class="lab{" red" if red else ""}" style="position:absolute;left:0;right:0;top:{int(h*0.55)}px;font-size:{int(w/3.6)}px;font-weight:600">{label}</div></div>')

def suitcase(open_=True, w=520, h=420):
    body = ('<rect x="60" y="150" width="400" height="240" rx="26" data-draw="0"/>'
            '<path data-draw="0.1" d="M200 150 V110 Q200 90 220 90 H300 Q320 90 320 110 V150"/>'
            '<path data-draw="0.2" d="M60 250 H460"/>')
    if open_:
        body += ('<g class="red"><rect class="red" x="420" y="40" width="70" height="50" rx="8" data-draw="0.5" transform="rotate(25 455 65)"/>'
                 '<circle class="red" cx="500" cy="150" r="26" data-draw="0.6"/>'
                 '<path class="red" data-draw="0.7" d="M440 0 l40 -20 l30 30 l-40 20 z"/></g>'
                 '<path class="thin red" data-draw="0.4" d="M400 120 q40 -40 70 -60 M430 180 q40 -10 50 -20"/>')
    else:
        body += '<path data-draw="0.3" d="M150 250 v-30 M370 250 v-30"/><rect x="235" y="235" width="50" height="34" rx="6" data-draw="0.35"/>'
    return svg(w, h, "0 -40 560 460", body)

def ear(w=300, h=380):
    return svg(w, h, "0 0 300 380", '<path data-draw="0" d="M70 140 Q70 30 170 30 Q270 30 260 150 Q252 210 200 240 Q170 260 170 300 Q170 350 120 350 Q80 350 75 310"/>'
               '<path data-draw="0.3" d="M120 150 Q120 90 170 90 Q215 90 210 145 Q206 180 175 190"/>'
               '<path class="thin" data-draw="0.6" d="M20 120 q-20 40 0 80 M-10 100 q-30 60 0 120"/>')

def headphones(w=360, h=340, q=False, bt=False):
    b = ('<path data-draw="0" d="M50 220 V170 Q50 40 180 40 Q310 40 310 170 V220"/>'
         '<rect x="30" y="200" width="70" height="110" rx="20" data-draw="0.2"/><rect x="260" y="200" width="70" height="110" rx="20" data-draw="0.2"/>')
    if bt:
        b += '<path class="thin" data-draw="0.5" d="M160 150 L200 185 L180 205 V115 L200 135 L160 170"/>'
    return svg(w, h, "0 0 360 340", b)

def btsym(w=180, h=260, red=False):
    c = ' class="red"' if red else ''
    return svg(w, h, "0 0 180 260", f'<path{c} data-draw="0" d="M40 80 L140 180 L90 230 V30 L140 80 L40 180"/>')

def phone(w=200, h=360):
    return svg(w, h, "0 0 200 360", '<rect x="15" y="10" width="170" height="340" rx="28" data-draw="0"/><path class="thin" data-draw="0.3" d="M80 35 H120"/><circle cx="100" cy="315" r="12" data-draw="0.4"/>')

def lock(open_=False, w=260, h=330, red=False):
    c = ' class="red"' if red else ''
    sh = 'M70 150 V95 Q70 30 130 30 Q190 30 190 95 V150' if not open_ else 'M70 150 V95 Q70 30 130 30 Q190 30 190 95 V110'
    if open_: sh = 'M70 150 V95 Q70 30 130 30 Q190 30 190 80'
    return svg(w, h, "0 0 260 330", f'<path{c} data-draw="0" d="{sh}"/><rect{c} x="30" y="150" width="200" height="160" rx="24" data-draw="0.2"/><path{c} data-draw="0.4" d="M130 210 V250"/>')

def keyboard(w=620, h=260):
    b = '<rect x="10" y="10" width="600" height="240" rx="20" data-draw="0"/>'
    for i in range(1, 10):
        b += f'<path class="thin" data-draw="{0.2+i*0.03}" d="M{10+i*60} 90 V250"/>'
    for i in [1, 2, 4, 5, 6, 8, 9]:
        b += f'<rect class="fill" x="{10+i*60-14}" y="90" width="28" height="95" rx="4"/>'
    b += '<path class="thin" data-draw="0.1" d="M10 90 H610"/><circle cx="60" cy="50" r="16" data-draw="0.3"/><circle cx="120" cy="50" r="16" data-draw="0.35"/>'
    return svg(w, h, "0 0 620 260", b)

def speaker(w=300, h=260, crossed=False):
    b = '<path data-draw="0" d="M30 95 H90 L160 40 V220 L90 165 H30 Z"/>'
    if crossed:
        b += '<path class="red" data-draw="0.4" d="M200 80 L280 180 M280 80 L200 180"/>'
    else:
        b += '<path data-draw="0.4" d="M200 90 Q230 130 200 170 M230 60 Q280 130 230 200"/>'
    return svg(w, h, "0 0 300 260", b)

def note(w=200, h=260):
    return svg(w, h, "0 0 200 260", '<path data-draw="0" d="M70 200 V40 L170 20 V170"/><ellipse cx="45" cy="205" rx="32" ry="24" class="fill"/><ellipse cx="145" cy="175" rx="32" ry="24" class="fill"/>')

def mic(w=220, h=340):
    return svg(w, h, "0 0 220 340", '<rect x="65" y="20" width="90" height="170" rx="45" data-draw="0"/><path data-draw="0.3" d="M30 150 Q30 250 110 250 Q190 250 190 150 M110 250 V310 M60 315 H160"/>')

def repeat(w=300, h=300):
    """Dvě šipky v kruhu; hroty počítané z tečny oblouku (lekce 10)."""
    cx, cy, r = 150, 150, 100
    def pt(a): return cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))
    def arc(a0, a1, d):
        x0, y0 = pt(a0); x1, y1 = pt(a1)
        tx, ty = -math.sin(math.radians(a1)), math.cos(math.radians(a1))
        nx, ny = math.cos(math.radians(a1)), math.sin(math.radians(a1))
        L, W = 34, 26
        bx, by = x1 - tx * L, y1 - ty * L
        p1 = (bx + nx * W, by + ny * W); p2 = (bx - nx * W, by - ny * W)
        return (f'<path data-draw="{d}" d="M{x0:.1f} {y0:.1f} A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}"/>'
                f'<path class="fill" d="M{x1 + tx * 8:.1f} {y1 + ty * 8:.1f} L{p1[0]:.1f} {p1[1]:.1f} L{p2[0]:.1f} {p2[1]:.1f} Z"/>')
    return svg(w, h, "0 0 300 300", arc(200, 330, 0) + arc(20, 150, 0.3))


def apple(w=200, h=220):
    """Červené jablko (ovoce, ne logo). Unikátní id gradientů (lekce 9)."""
    a, l = uid('ag'), uid('lg')
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 200 220" style="overflow:visible;filter:drop-shadow(0 6px 10px rgba(0,0,0,.5))">'
            f'<defs><radialGradient id="{a}" cx="38%" cy="35%" r="70%"><stop offset="0" stop-color="#ff7a6e"/><stop offset=".45" stop-color="#e3201b"/><stop offset="1" stop-color="#8e0b0b"/></radialGradient>'
            f'<linearGradient id="{l}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7fd34a"/><stop offset="1" stop-color="#2f8a1f"/></linearGradient></defs>'
            f'<path d="M100 62 C70 40 18 46 14 104 C10 160 48 212 78 212 C90 212 94 205 100 205 C106 205 110 212 122 212 C152 212 190 160 186 104 C182 46 130 40 100 62 Z" fill="url(#{a})"/>'
            '<ellipse cx="62" cy="92" rx="16" ry="26" fill="#fff" opacity=".35" transform="rotate(25 62 92)"/>'
            '<path d="M100 66 C100 45 104 28 114 14" stroke="#5a3415" stroke-width="9" fill="none" stroke-linecap="round"/>'
            f'<path d="M108 40 C120 12 160 8 172 18 C160 44 128 52 108 40 Z" fill="url(#{l})"/></svg>')


def snow(w=160):
    b = ''.join(f'<path data-draw="{0.05 * i}" d="M80 80 L{80 + 70 * math.cos(i * 1.0472):.1f} {80 + 70 * math.sin(i * 1.0472):.1f}"/>' for i in range(6))
    b += ''.join(f'<path class="thin" d="M{80 + 45 * math.cos(i * 1.0472) + 14 * math.cos(i * 1.0472 + 2.2):.1f} {80 + 45 * math.sin(i * 1.0472) + 14 * math.sin(i * 1.0472 + 2.2):.1f} L{80 + 45 * math.cos(i * 1.0472):.1f} {80 + 45 * math.sin(i * 1.0472):.1f} L{80 + 45 * math.cos(i * 1.0472) + 14 * math.cos(i * 1.0472 - 2.2):.1f} {80 + 45 * math.sin(i * 1.0472) + 14 * math.sin(i * 1.0472 - 2.2):.1f}"/>' for i in range(6))
    return svg(w, w, "0 0 160 160", b)


def disc_lp(w=400, red_inner=False):
    """Gramofonová deska shora."""
    b = '<circle cx="200" cy="200" r="190" data-draw="0"/>'
    for i, r in enumerate([165, 140, 115, 95]):
        c = ' class="thin red"' if (red_inner and r == 95) else ' class="thin"'
        b += f'<circle{c} cx="200" cy="200" r="{r}" data-draw="{0.1 + i * 0.08}"/>'
    b += '<circle cx="200" cy="200" r="55" data-draw="0.4"/><circle class="fill" cx="200" cy="200" r="9"/>'
    return svg(w, w, "0 0 400 400", b)


def eye(w=360):
    return svg(w, int(w * 0.6), "0 0 300 180", '<path data-draw="0" d="M20 90 Q150 -20 280 90 Q150 200 20 90 Z"/><circle cx="150" cy="90" r="42" data-draw="0.3"/><circle class="fill" cx="150" cy="90" r="16"/>')


def socket(w=300):
    return svg(w, w, "0 0 200 200", '<rect x="20" y="20" width="160" height="160" rx="30" data-draw="0"/><circle cx="100" cy="100" r="55" data-draw="0.2"/>'
               '<circle class="fill" cx="78" cy="100" r="9"/><circle class="fill" cx="122" cy="100" r="9"/>')


def power(w=220, red=True):
    c = ' class="red"' if red else ''
    return svg(w, w, "0 0 200 200", f'<path{c} data-draw="0" d="M60 55 A75 75 0 1 0 140 55"/><path{c} data-draw="0.2" d="M100 25 V100"/>')


def plug(w=360):
    return svg(w, int(w * 1.1), "0 0 300 330", '<rect x="70" y="40" width="160" height="150" rx="24" data-draw="0"/><path data-draw="0.2" d="M120 40 V0 M180 40 V0"/><path data-draw="0.3" d="M150 190 V250 Q150 300 100 320"/>')


def stopwatch(w=280, h=320):
    return svg(w, h, "0 0 280 320", '<circle cx="140" cy="180" r="115" data-draw="0"/><path data-draw="0.2" d="M110 30 H170 M140 30 V65"/><path data-draw="0.4" d="M140 180 L205 120"/><path class="thin" data-draw="0.5" d="M230 70 L250 50"/>')

def browser(w=640, h=420):
    return svg(w, h, "0 0 640 420", '<rect x="10" y="10" width="620" height="400" rx="22" data-draw="0"/><path data-draw="0.2" d="M10 75 H630"/>'
               '<circle cx="50" cy="43" r="10" class="fill"/><circle cx="85" cy="43" r="10" class="fill"/><circle cx="120" cy="43" r="10" class="fill"/>'
               '<rect x="90" y="120" width="210" height="230" rx="16" data-draw="0.4"/><rect x="340" y="120" width="210" height="230" rx="16" data-draw="0.5"/>'
               '<circle cx="195" cy="200" r="38" data-draw="0.6"/><path data-draw="0.7" d="M130 320 Q195 240 260 320"/>'
               '<circle cx="445" cy="200" r="38" data-draw="0.6"/><path data-draw="0.7" d="M380 320 Q445 240 510 320"/>')

def jack(w=520, h=200):
    return svg(w, h, "0 0 520 200", '<path data-draw="0" d="M0 100 Q120 100 180 100"/><rect x="180" y="70" width="150" height="60" rx="14" data-draw="0.2"/>'
               '<path data-draw="0.4" d="M330 100 H460"/><path class="thin" data-draw="0.5" d="M390 85 V115 M425 85 V115"/><circle cx="470" cy="100" r="12" class="fill"/>')

def disc(w=260, h=260):
    return svg(w, h, "0 0 260 260", '<circle cx="130" cy="130" r="115" data-draw="0"/><circle cx="130" cy="130" r="30" data-draw="0.3"/><path class="thin" data-draw="0.5" d="M130 60 A70 70 0 0 1 200 130"/>')

def fader(w=420, h=320):
    b = '<rect x="10" y="10" width="400" height="300" rx="22" data-draw="0"/>'
    for i, y in enumerate([150, 90, 200, 120]):
        x = 80 + i * 90
        b += f'<path class="thin" data-draw="{0.2+i*0.1}" d="M{x} 50 V270"/><rect class="fill" x="{x-24}" y="{y}" width="48" height="26" rx="6"/>'
    return svg(w, h, "0 0 420 320", b)

def cursor(w=90, h=110):
    return svg(w, h, "0 0 90 110", '<path class="white" style="fill:#fff" d="M10 5 L10 90 L32 70 L48 105 L62 98 L46 64 L76 64 Z"/>', cls='n')

def comment(w=300, h=260):
    return svg(w, h, "0 0 300 260", '<path data-draw="0" d="M30 30 H270 V180 H120 L60 235 V180 H30 Z"/><path class="thin" data-draw="0.3" d="M70 80 H230 M70 125 H190"/>')

def pc(w=300, h=260):
    return svg(w, h, "0 0 300 260", '<rect x="15" y="15" width="270" height="170" rx="14" data-draw="0"/><path data-draw="0.3" d="M150 185 V225 M90 235 H210"/>')
