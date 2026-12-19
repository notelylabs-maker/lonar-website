"""Custom SVG visuals for the Lonar site: 3D corrugated board, paper reel spec, flute profiles."""
import math

C30, S30 = math.cos(math.radians(30)), 0.5
W, D = 300, 170          # board size along x (flute direction across) and y (depth)
S = 1.0

def P(x, y, z):
    return ((x - y) * C30 * S, (x + y) * S30 * S - z * S)

def pts(*ps):
    return ' '.join('%.1f,%.1f' % P(*p) for p in ps)

def box(z0, z1, top, front, side):
    """A flat liner sheet from z0 to z1: top face + two visible edge faces (y=D and x=W)."""
    return ('<polygon class="f-top" fill="%s" points="%s"/>' % (top, pts((0, 0, z1), (W, 0, z1), (W, D, z1), (0, D, z1))) +
            '<polygon fill="%s" points="%s"/>' % (front, pts((0, D, z0), (W, D, z0), (W, D, z1), (0, D, z1))) +
            '<polygon fill="%s" points="%s"/>' % (side, pts((W, 0, z0), (W, D, z0), (W, D, z1), (W, 0, z1))))

def flute(z0, z1, period=30):
    """Corrugated medium: a wave on the front edge plus ridge lines running back."""
    amp = (z1 - z0) / 2
    n = 120
    wave = 'M' + ' L'.join('%.1f %.1f' % P(W * i / n, D, z0 + amp - amp * math.cos(2 * math.pi * (W * i / n) / period)) for i in range(n + 1))
    ridges = ''
    k = 0
    while k * period <= W:
        x = k * period + period / 2
        if x <= W:
            a = P(x, D, z1); b = P(x, 0, z1)
            ridges += '<path class="ridge" pathLength="1" d="M%.1f %.1fL%.1f %.1f"/>' % (a[0], a[1], b[0], b[1])
        k += 1
    sx0, sy0 = P(W, 0, z0); sx1, sy1 = P(W, D, z0)
    edge = '<polygon class="f-edge" points="%s"/>' % pts((W, 0, z0), (W, D, z0), (W, D, z1), (W, 0, z1))
    return edge + ridges + '<path class="wave" pathLength="1" d="%s"/>' % wave

def label(z, text):
    x, y = P(W, 0, z)
    return ('<g class="tag"><circle cx="%.1f" cy="%.1f" r="3.5"/><path d="M%.1f %.1fH%.1f"/><text x="%.1f" y="%.1f">%s</text></g>'
            % (x, y, x, y, x + 120, x + 20, y - 8, text))

LIN = 8; FL = 34
def board3d():
    kraft = ('#C9935C', '#A8733F', '#8F6134')
    white = ('#F4EEE3', '#D8CDBA', '#C4B7A1')
    # z positions for double wall; single wall drops the top liner by (LIN + FL)
    layers = [
        # key, role, z0, z1, kind, single index, double index, drop in single, only double
        ('bottom', 'Inner liner', 0, LIN, 'liner-k', 0, 0, 0, False),
        ('flute', 'Fluting', LIN, LIN + FL, 'flute', 1, 1, 0, False),
        ('middle', 'Middle liner', LIN + FL, 2 * LIN + FL, 'liner-k', 0, 2, 0, True),
        ('flute2', 'Fluting', 2 * LIN + FL, 2 * LIN + 2 * FL, 'flute', 0, 3, 0, True),
        ('top', 'Outer liner', 2 * LIN + 2 * FL, 3 * LIN + 2 * FL, 'liner-w', 2, 4, LIN + FL, False),
    ]
    out = []
    for key, role, z0, z1, kind, i_s, i_d, drop, only_d in reversed(layers[:]):
        pass
    # paint order: back-to-front = bottom first
    for key, role, z0, z1, kind, i_s, i_d, drop, only_d in layers:
        if kind == 'flute':
            body = flute(z0, z1)
            hl = 'flute'
        else:
            body = box(z0, z1, *(white if kind == 'liner-w' else kraft))
            hl = key
        cls = 'lyr' + (' only-double' if only_d else '')
        out.append('<g class="%s" data-layer="%s" style="--is:%d;--id:%d;--ds:%dpx">%s%s</g>'
                   % (cls, hl, i_s, i_d, drop, body, label((z0 + z1) / 2, role)))
    return ('<svg class="board3d single" viewBox="-165 -250 585 540" role="img" aria-labelledby="b3t b3d">'
            '<title id="b3t">Corrugated board, shown in 3D</title>'
            '<desc id="b3d">An outer liner on top, a fluted corrugating medium in the middle and an inner liner underneath. Double-wall board adds a second fluting layer and a middle liner.</desc>'
            '<ellipse class="shadow" cx="%.1f" cy="%.1f" rx="250" ry="34"/>' % (P(W / 2, D / 2, 0)[0], P(W, D, 0)[1] + 10) +
            ''.join(out) + '</svg>')


def reel_spec():
    """A standing paper reel with animated dimension lines."""
    cx, top, bot, rx, ry = 230, 96, 330, 128, 38
    rings = ''.join('<ellipse cx="%d" cy="%d" rx="%.1f" ry="%.1f"/>' % (cx, top, rx * k, ry * k) for k in [x / 20 for x in range(5, 20, 1)])
    return ('<svg class="reel-spec" viewBox="0 0 520 430" role="img" aria-labelledby="rst rsd">'
            '<title id="rst">What to specify for a paper reel</title>'
            '<desc id="rsd">A standing paper reel with its reel width, diameter, core size and basis weight marked.</desc>'
            '<defs><linearGradient id="rsg" x1="0" x2="1"><stop offset="0" stop-color="#8F6134"/><stop offset=".35" stop-color="#C9935C"/><stop offset=".7" stop-color="#B07A45"/><stop offset="1" stop-color="#7A5230"/></linearGradient></defs>'
            '<ellipse class="rs-shadow" cx="%d" cy="%d" rx="%d" ry="%d"/>' % (cx + 14, bot + 12, rx + 18, ry) +
            '<path fill="url(#rsg)" d="M%d %dV%dA%d %d 0 0 0 %d %dV%dZ"/>' % (cx - rx, top, bot, rx, ry, cx + rx, bot, top) +
            '<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="#D9AE78"/>' % (cx, top, rx, ry) +
            '<g class="rs-rings" fill="none" stroke="#A8733F" stroke-width=".8" opacity=".55">' + rings + '</g>' +
            '<ellipse data-dim="core" class="rs-core" cx="%d" cy="%d" rx="24" ry="7.2"/>' % (cx, top) +
            # sheet unrolling from the reel (basis weight)
            '<path data-dim="gsm" class="rs-sheet" d="M%d %d C %d %d %d %d %d %d L %d %d C %d %d %d %d %d %d Z"/>' % (
                cx + rx, top + 40, cx + rx + 40, top + 60, cx + rx + 70, top + 150, cx + rx + 110, top + 178,
                cx + rx + 110, top + 250, cx + rx + 70, top + 222, cx + rx + 40, top + 132, cx + rx, top + 112) +
            # dimension lines
            '<g class="dims">'
            '<g data-dim="width"><path class="dl" pathLength="1" d="M%d %dV%d"/><path class="tk" d="M%d %dh16M%d %dh16"/><text x="%d" y="%d" class="dt" transform="rotate(-90 %d %d)">Reel width</text></g>' % (
                cx - rx - 34, top, bot, cx - rx - 42, top, cx - rx - 42, bot, cx - rx - 46, (top + bot) / 2 + 40, cx - rx - 46, (top + bot) / 2) +
            '<g data-dim="diameter"><path class="dl" pathLength="1" d="M%d %dH%d"/><path class="tk" d="M%d %dv16M%d %dv16"/><text x="%d" y="%d" class="dt" text-anchor="middle">Diameter</text></g>' % (
                cx - rx, top - ry - 26, cx + rx, cx - rx, top - ry - 34, cx + rx, top - ry - 34, cx, top - ry - 36) +
            '<g data-dim="core"><path class="dl" pathLength="1" d="M%d %dL%d %dH%d"/><text x="%d" y="%d" class="dt">Core size</text></g>' % (
                cx + 20, top + 2, cx + 70, top + 52, cx + 98, cx + 104, top + 56) +
            '<g data-dim="gsm"><path class="dl" pathLength="1" d="M%d %dL%d %d"/><text x="%d" y="%d" class="dt" text-anchor="end">Basis weight (GSM)</text></g>' % (
                cx + rx + 96, top + 236, cx + rx + 60, bot + 60, cx + rx + 64, bot + 78) +
            '</g></svg>')


def flute_profiles():
    rows = [('E', 'Fine', 4.5, 13), ('B', 'Medium', 7.5, 21), ('C', 'Thicker', 10, 27)]
    out = []
    y = 26
    for name, desc, amp, per in rows:
        n = 140
        d = 'M' + ' L'.join('%.1f %.1f' % (90 + 300 * i / n, y - amp * math.cos(2 * math.pi * (300 * i / n) / per)) for i in range(n + 1))
        out.append('<text x="0" y="%d" class="fp-n">%s</text><text x="22" y="%d" class="fp-d">%s</text>'
                   '<path class="fp-l" d="M90 %.1fH390M90 %.1fH390"/><path class="fp-w" pathLength="1" d="%s"/>'
                   % (y + 5, name, y + 5, desc, y - amp - 2, y + amp + 2, d))
        y += 44
    return ('<figure class="flutes-fig" data-reveal="fade"><svg viewBox="0 0 400 %d" role="img" aria-label="Relative heights of E, B and C flute profiles">%s</svg>'
            '<figcaption>Common flute profiles, shown to relative scale for illustration.</figcaption></figure>' % (y - 10, ''.join(out)))
