"""Detailed 2D objects (SVG) for the Lonar home page.
Reels: gradient body, wound rings (rotatable group = spin), core tube, label, seam, peeling sheet, grain.
Props: isometric board stack, printed carton, corrugated roll. All static SVG; motion is CSS transforms."""
import math, random

PAL = {
    'kraft': dict(d='#5B3519', m='#B47B45', h='#E2B07A', l='#8E5A2E', face='#D7A66F', face2='#B7834F', ring='#8A5A2F', edge='#6E4422'),
    'white': dict(d='#A79C8A', m='#EFE9DE', h='#FFFFFF', l='#D3C9B8', face='#F7F2E9', face2='#E3DACB', ring='#C8BCA8', edge='#B9AD99'),
    'test':  dict(d='#4E3B2A', m='#9C8064', h='#C9AE8E', l='#76604A', face='#BFA383', face2='#9F8466', ring='#7C644C', edge='#5E4936'),
}

def reel(kind='kraft', uid='r', w=400, label=None, tail=True, seed=1):
    p = PAL[kind]; rnd = random.Random(seed)
    cx, top, bot, rx, ry = 200, 118, 352, 150, 46
    rings = []
    r = 1.0
    while r > 0.2:
        op = round(rnd.uniform(.18, .6), 2); sw = round(rnd.uniform(.4, 1.1), 2)
        col = p['ring'] if rnd.random() > .25 else p['edge']
        rings.append('<circle r="%.1f" stroke="%s" stroke-width="%s" stroke-opacity="%s"%s/>' % (
            rx * r, col, sw, op, ' stroke-dasharray="%d %d"' % (rnd.randint(30, 200), rnd.randint(2, 14)) if rnd.random() < .35 else ''))
        r -= rnd.uniform(.006, .016)
    body = f'M{cx-rx} {top}V{bot}A{rx} {ry} 0 0 0 {cx+rx} {bot}V{top}Z'
    lbl = ''
    if label:
        lx = cx - 46
        bars = ''.join('<rect x="%.1f" y="%d" width="%.1f" height="16" fill="#1B1B1B"/>' % (lx + 10 + i * 2.6, 262, rnd.choice([.8, 1.2, 1.8])) for i in range(22))
        lbl = (f'<g class="lbl"><path d="M{lx} 214 Q{cx} 222 {lx+92} 214 L{lx+92} 286 Q{cx} 294 {lx} 286Z" fill="#FBF8F1"/>'
               f'<path d="M{lx} 214 Q{cx} 222 {lx+92} 214" fill="none" stroke="#0C2541" stroke-width="5"/>'
               f'<text x="{lx+8}" y="236" font-family="Archivo,Arial" font-weight="800" font-size="11" fill="#0C2541" letter-spacing="1">LONAR</text>'
               f'<text x="{lx+8}" y="250" font-family="Inter,Arial" font-weight="600" font-size="6.5" fill="#965629" letter-spacing=".8">{label}</text>'
               f'{bars}<text x="{lx+10}" y="284" font-family="Inter,Arial" font-size="5" fill="#555">ILLUSTRATIVE</text></g>')
    tail_svg = ''
    if tail:
        tail_svg = (f'<path class="tail" d="M{cx+rx-4} 190 C {cx+rx+40} 205 {cx+rx+30} 300 {cx+rx+90} 372 L {cx+rx+150} 372 C {cx+rx+80} 300 {cx+rx+56} 220 {cx+rx-2} 250 Z" fill="url(#{uid}t)"/>'
                    f'<path d="M{cx+rx+90} 372 L {cx+rx+150} 372" stroke="{p["d"]}" stroke-width="1.2"/>')
    return f'''<svg class="obj reel reel--{kind}" viewBox="0 0 {w + (150 if tail else 0)} 440" aria-hidden="true" focusable="false">
<defs>
 <linearGradient id="{uid}b" x1="0" x2="1"><stop offset="0" stop-color="{p['d']}"/><stop offset=".18" stop-color="{p['l']}"/><stop offset=".34" stop-color="{p['m']}"/><stop offset=".42" stop-color="{p['h']}"/><stop offset=".5" stop-color="{p['m']}"/><stop offset=".78" stop-color="{p['l']}"/><stop offset="1" stop-color="{p['d']}"/></linearGradient>
 <radialGradient id="{uid}f" cx=".46" cy=".42" r=".6"><stop offset="0" stop-color="{p['face']}"/><stop offset=".85" stop-color="{p['face2']}"/><stop offset="1" stop-color="{p['edge']}"/></radialGradient>
 <linearGradient id="{uid}v" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset=".8" stop-color="#000" stop-opacity=".12"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></linearGradient>
 <linearGradient id="{uid}t" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{p['l']}"/><stop offset=".5" stop-color="{p['m']}"/><stop offset="1" stop-color="{p['d']}"/></linearGradient>
 <linearGradient id="{uid}c" x1="0" x2="1"><stop offset="0" stop-color="#3A2A1A"/><stop offset=".5" stop-color="#8A6A48"/><stop offset="1" stop-color="#3A2A1A"/></linearGradient>
 <clipPath id="{uid}k"><path d="{body}"/></clipPath>
 <filter id="{uid}n" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="{seed}"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .09 0"/></filter>
 <radialGradient id="{uid}s" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#000" stop-opacity=".55"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
</defs>
<ellipse cx="{cx+14}" cy="{bot+8}" rx="{rx+40}" ry="{ry*0.75}" fill="url(#{uid}s)"/>
{tail_svg}
<path d="{body}" fill="url(#{uid}b)"/>
<g clip-path="url(#{uid}k)">
 <rect x="{cx-rx}" y="{top}" width="{2*rx}" height="{bot-top+ry}" filter="url(#{uid}n)"/>
 <rect class="sheen" x="{cx-rx-60}" y="{top-20}" width="70" height="{bot-top+ry+40}" fill="#fff" opacity=".16" transform="skewX(-12)"/>
 <path d="M{cx+rx*0.58} {top+30} C {cx+rx*0.6} {top+100} {cx+rx*0.56} {bot-60} {cx+rx*0.6} {bot+30}" stroke="{p['d']}" stroke-opacity=".35" fill="none"/>
 <rect x="{cx-rx}" y="{top}" width="{2*rx}" height="{bot-top+ry}" fill="url(#{uid}v)"/>
</g>
{lbl}
<ellipse cx="{cx}" cy="{top}" rx="{rx}" ry="{ry}" fill="url(#{uid}f)"/>
<g transform="translate({cx} {top}) scale(1 {ry/rx:.4f})"><g class="spin" fill="none">{''.join(rings)}</g></g>
<ellipse cx="{cx}" cy="{top}" rx="{rx-1}" ry="{ry-0.5}" fill="none" stroke="#fff" stroke-opacity=".35"/>
<ellipse cx="{cx}" cy="{top+1}" rx="31" ry="9.5" fill="url(#{uid}c)"/>
<ellipse cx="{cx}" cy="{top}" rx="31" ry="9.5" fill="none" stroke="#2A1D12" stroke-width="1.2"/>
<ellipse cx="{cx}" cy="{top+1.5}" rx="22" ry="6.6" fill="#140D07"/>
<path d="M{cx-22} {top+1.5} A22 6.6 0 0 1 {cx+22} {top+1.5}" fill="none" stroke="#6B5038" stroke-width="2"/>
</svg>'''


C30 = math.cos(math.radians(30))
def iso(x, y, z, s=1.0, ox=0, oy=0):
    return (ox + (x - y) * C30 * s, oy + (x + y) * 0.5 * s - z * s)

def pts(*a):
    return ' '.join('%.1f,%.1f' % p for p in a)

def board_stack(uid='bs', n=9):
    W, D, T = 240, 160, 9
    out = []
    for i in range(n):
        z0 = i * (T + 1.5); z1 = z0 + T
        P = lambda x, y, z: iso(x + (i % 3) * 3, y - (i % 2) * 4, z, 1, 200, 150)
        out.append('<polygon fill="#C99A63" points="%s"/>' % pts(P(0, 0, z1), P(W, 0, z1), P(W, D, z1), P(0, D, z1)))
        out.append('<polygon fill="#9C6C3D" points="%s"/>' % pts(P(0, D, z0), P(W, D, z0), P(W, D, z1), P(0, D, z1)))
        out.append('<polygon fill="#875B31" points="%s"/>' % pts(P(W, 0, z0), P(W, D, z0), P(W, D, z1), P(W, 0, z1)))
        # flute edge: little arches along the front edge
        fl = 'M' + ' L'.join('%.1f %.1f' % P(W * k / 60, D, z0 + T / 2 + 3.2 * math.sin(k * math.pi)) for k in range(61))
        out.append('<path d="%s" fill="none" stroke="#5E3D1F" stroke-width=".8" opacity=".8"/>' % fl)
    return '<svg class="obj prop" viewBox="0 0 520 380" aria-hidden="true" focusable="false"><ellipse cx="270" cy="330" rx="230" ry="30" fill="rgba(0,0,0,.3)"/>' + ''.join(out) + '</svg>'

def carton(uid='ca'):
    W, D, H = 200, 140, 150
    P = lambda x, y, z: iso(x, y, z, 1, 220, 170)
    s = []
    s.append('<polygon fill="#B98552" points="%s"/>' % pts(P(0, D, 0), P(W, D, 0), P(W, D, H), P(0, D, H)))
    s.append('<polygon fill="#9A6A3A" points="%s"/>' % pts(P(W, 0, 0), P(W, D, 0), P(W, D, H), P(W, 0, H)))
    s.append('<polygon fill="#D3A26C" points="%s"/>' % pts(P(0, 0, H), P(W, 0, H), P(W, D, H), P(0, D, H)))
    # open flaps
    s.append('<polygon fill="#C68F58" points="%s"/>' % pts(P(0, D, H), P(W, D, H), P(W, D + 60, H + 50), P(0, D + 60, H + 50)))
    s.append('<polygon fill="#A97743" points="%s"/>' % pts(P(W, 0, H), P(W, D, H), P(W + 55, D, H + 45), P(W + 55, 0, H + 45)))
    s.append('<polygon fill="#2A1C10" opacity=".55" points="%s"/>' % pts(P(10, 10, H), P(W - 10, 10, H), P(W - 10, D - 10, H), P(10, D - 10, H)))
    # white top printed panel on the front face
    s.append('<polygon fill="#F6F1E8" points="%s"/>' % pts(P(25, D, 25), P(W - 25, D, 25), P(W - 25, D, H - 25), P(25, D, H - 25)))
    for k, c in enumerate(['#C27A45', '#0C2541', '#C27A45']):
        z = 45 + k * 18
        s.append('<polygon fill="%s" points="%s"/>' % (c, pts(P(40, D, z), P(W - 40 - k * 30, D, z), P(W - 40 - k * 30, D, z + 8), P(40, D, z + 8))))
    s.append('<path d="M%s L%s" stroke="#7A4E26" stroke-width="2" stroke-dasharray="6 4"/>' % ('%.1f %.1f' % P(W / 2, 0, H + .5), '%.1f %.1f' % P(W / 2, D, H + .5)))
    return '<svg class="obj prop" viewBox="0 0 520 420" aria-hidden="true" focusable="false"><ellipse cx="260" cy="370" rx="200" ry="28" fill="rgba(0,0,0,.25)"/>' + ''.join(s) + '</svg>'

def corrugated_roll(uid='cr', seed=3):
    rnd = random.Random(seed)
    layers = []
    for r in range(58, 190, 11):
        n = max(28, int(r / 2.6))
        ptsl = []
        for i in range(n * 10 + 1):
            a = 2 * math.pi * i / (n * 10)
            rr = r + 4 * math.sin(a * n)
            ptsl.append('%.1f,%.1f' % (210 + rr * math.cos(a), 210 + rr * math.sin(a)))
        layers.append('<polyline points="%s" stroke="#6E4422" stroke-width="1.5"/>' % ' '.join(ptsl))
        layers.append('<circle cx="210" cy="210" r="%.1f" stroke="#E7C18F" stroke-width="2.2"/>' % (r + 5.5))
    return f'''<svg class="obj prop" viewBox="0 0 420 440" aria-hidden="true" focusable="false">
<defs><radialGradient id="{uid}g" cx=".45" cy=".42" r=".6"><stop offset="0" stop-color="#F0CC9A"/><stop offset=".8" stop-color="#C08B55"/><stop offset="1" stop-color="#7C4F27"/></radialGradient>
<radialGradient id="{uid}s" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#000" stop-opacity=".5"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient></defs>
<ellipse cx="220" cy="410" rx="190" ry="24" fill="url(#{uid}s)"/>
<circle cx="210" cy="210" r="196" fill="url(#{uid}g)"/>
<g class="spin-flat" fill="none" opacity=".85">{''.join(layers)}</g>
<circle cx="210" cy="210" r="196" fill="none" stroke="#5B3519" stroke-width="3"/>
<circle cx="210" cy="210" r="48" fill="#8A6A48"/><circle cx="210" cy="210" r="38" fill="#140D07"/>
</svg>'''

def board_piece(uid='bp', w=120):
    """Small floating offcut of corrugated board (for hero foreground)."""
    W, D, T = w, w * 0.62, 10
    P = lambda x, y, z: iso(x, y, z, 1, 90, 40)
    fl = 'M' + ' L'.join('%.1f %.1f' % P(W * k / 30, D, T / 2 + 3 * math.sin(k * math.pi)) for k in range(31))
    return ('<svg class="piece" viewBox="0 0 210 150" aria-hidden="true" focusable="false">'
            '<polygon fill="#D2A06C" points="%s"/><polygon fill="#A06F3E" points="%s"/><polygon fill="#8C5F33" points="%s"/>'
            '<path d="%s" fill="none" stroke="#5E3D1F" stroke-width="1"/></svg>') % (
        pts(P(0, 0, T), P(W, 0, T), P(W, D, T), P(0, D, T)), pts(P(0, D, 0), P(W, D, 0), P(W, D, T), P(0, D, T)),
        pts(P(W, 0, 0), P(W, D, 0), P(W, D, T), P(W, 0, T)), fl)
