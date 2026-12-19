"""2D hero objects (SVG) for the chapter home page: paper reels per grade and a fluting roll.
Pure SVG with gradients, so they are crisp, light and animate with transform only."""
import math

GRADES = {
    # name: (body dark, body mid, body light, face, ring stroke)
    'kraft':   ('#6E4524', '#B98552', '#8C5B31', '#D2A06C', '#9A6738'),
    'test':    ('#5E4733', '#A88B6C', '#7C6248', '#C4A887', '#8A6E52'),
    'white':   ('#B9AE9C', '#F4EFE6', '#D9D0C2', '#FBF8F2', '#CFC5B4'),
    'navy':    ('#1A2E48', '#3B5373', '#24395A', '#5A7393', '#2E4566'),
}

def reel(key='kraft', uid='r', white_top=False):
    d, m, l, face, ring = GRADES[key]
    cx, top, bot, rx, ry = 200, 110, 330, 150, 46
    rings = ''.join('<ellipse cx="%d" cy="%d" rx="%.1f" ry="%.1f"/>' % (cx, top, rx * k, ry * k)
                    for k in [x / 24 for x in range(7, 24)])
    wt = ''
    if white_top:  # thin white outer layer on the body edge
        wt = '<path d="M%d %dV%dA%d %d 0 0 0 %d %dV%dA%d %d 0 0 1 %d %dZ" fill="#F6F1E8" opacity=".9"/>' % (
            cx - rx, top, bot, rx, ry, cx + rx, bot, top, rx, ry, cx - rx, top)
        wt = ''  # face colour already shows it; keep markup light
    return f'''<svg class="obj" viewBox="0 0 400 420" aria-hidden="true" focusable="false">
  <defs>
    <linearGradient id="{uid}b" x1="0" x2="1"><stop offset="0" stop-color="{d}"/><stop offset=".38" stop-color="{m}"/><stop offset=".62" stop-color="{l}"/><stop offset="1" stop-color="{d}"/></linearGradient>
    <radialGradient id="{uid}f" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{face}"/><stop offset="1" stop-color="{l}"/></radialGradient>
    <linearGradient id="{uid}s" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/></linearGradient>
  </defs>
  <path fill="url(#{uid}b)" d="M{cx-rx} {top}V{bot}A{rx} {ry} 0 0 0 {cx+rx} {bot}V{top}Z"/>
  <path fill="url(#{uid}s)" d="M{cx-rx} {top}V{bot}A{rx} {ry} 0 0 0 {cx+rx} {bot}V{top}Z"/>
  <ellipse cx="{cx}" cy="{top}" rx="{rx}" ry="{ry}" fill="url(#{uid}f)"/>
  <g class="rings" fill="none" stroke="{ring}" stroke-width=".9" opacity=".55">{rings}</g>
  <ellipse cx="{cx}" cy="{top}" rx="24" ry="7.4" fill="#2A1C10"/>
  <ellipse cx="{cx}" cy="{top-1}" rx="24" ry="7.4" fill="none" stroke="#000" stroke-opacity=".35"/>
</svg>'''

def flute_roll(uid='fl'):
    """A short roll of single-face corrugated (fluting showing) seen from the end."""
    waves = []
    for r in range(70, 176, 15):
        n = max(24, int(r / 3))
        pts = []
        for i in range(n * 8 + 1):
            a = 2 * math.pi * i / (n * 8)
            rr = r + 4.5 * math.sin(a * n)
            pts.append('%.1f,%.1f' % (200 + rr * math.cos(a), 205 + rr * math.sin(a) * .98))
        waves.append('<polyline points="%s"/>' % ' '.join(pts))
    return f'''<svg class="obj" viewBox="0 0 400 420" aria-hidden="true" focusable="false">
  <defs><radialGradient id="{uid}g" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#E8C08E"/><stop offset="1" stop-color="#A66E3A"/></radialGradient></defs>
  <circle cx="200" cy="205" r="186" fill="url(#{uid}g)"/>
  <g fill="none" stroke="#7A4A22" stroke-width="1.6" opacity=".75">{''.join(waves)}</g>
  <circle cx="200" cy="205" r="52" fill="#2A1C10"/>
</svg>'''
