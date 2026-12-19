import json, os, glob, re, html as H

import pathlib as _pl
ROOT = str(_pl.Path(__file__).resolve().parents[2])
BASE = 'https://notelylabs-maker.github.io/lonar-website/'
EMAIL = 'info@ltc-ltd.net'
ASSET_V = '8'  # bump to force browsers to load fresh CSS/JS after an update
RC = 'RC 8080526'
ADDR_LINES = ['Plot 294, Leventis Close', 'Central Business District', 'Abuja, FCT, Nigeria']
G = json.load(open(os.path.join(os.path.dirname(__file__), 'glyphs.json')))

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg>'

def flute(cls='flute', draw=True, amp=10, period=48, w=1200, h=28):
    pts = []
    n = w // period
    d = f'M0 {h/2}'
    for i in range(n * 2):
        x = (i + 1) * period / 2
        cy = h/2 - amp if i % 2 == 0 else h/2 + amp
        d += f' Q {x - period/4} {cy} {x} {h/2}'
    return (f'<svg class="{cls}{" draw" if draw else ""}" viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
            f'<path pathLength="1" d="{d}"/></svg>')

def widths(name):
    fs = glob.glob(f'{ROOT}/assets/images/photos/{name}-*.webp')
    ws = sorted(int(re.search(r'-(\d+)\.webp$', f).group(1)) for f in fs)
    if not ws: raise SystemExit('missing photo ' + name)
    return ws

DIMS = {}
def dims(name):
    if name not in DIMS:
        from PIL import Image
        w = widths(name)[-1]
        im = Image.open(f'{ROOT}/assets/images/photos/{name}-{w}.webp')
        DIMS[name] = im.size
    return DIMS[name]

def img(name, alt, sizes='100vw', eager=False, cls='', default=1080):
    ws = widths(name)
    W, Hh = dims(name)
    src = f'assets/images/photos/{name}-{default if default in ws else ws[-1]}.webp'
    srcset = ', '.join(f'assets/images/photos/{name}-{w}.webp {w}w' for w in ws)
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ''
    return (f'<img{c} src="{src}" srcset="{srcset}" sizes="{sizes}" width="{W}" height="{Hh}" '
            f'alt="{H.escape(alt)}" decoding="async" {load}>')

NAV = [('about.html', 'About'), ('products.html', 'Products'), ('industries.html', 'Industries'), ('services.html', 'Services'), ('contact.html', 'Contact')]

ORG_LD = {
    "@context": "https://schema.org", "@type": "Organization",
    "@id": BASE + "#organization",
    "name": "Lonar Trading Company Limited", "legalName": "Lonar Trading Company Limited",
    "url": BASE, "logo": BASE + "assets/images/brand/lonar-logo.png",
    "description": "Nigerian trading and sourcing company focused on paper and paper-related raw materials for paper converting, printing, packaging and carton manufacturing, with a secondary activity in selected agricultural commodities.",
    "email": EMAIL,
    "identifier": {"@type": "PropertyValue", "propertyID": "CAC RC Number", "value": RC},
    "address": {"@type": "PostalAddress", "streetAddress": "Plot 294, Leventis Close", "addressLocality": "Central Business District, Abuja", "addressRegion": "FCT", "addressCountry": "NG"},
    "areaServed": {"@type": "Country", "name": "Nigeria"},
    "knowsAbout": ["Kraftliner", "Testliner", "White top testliner", "Fluting paper", "Packaging board", "Paperboard", "Corrugated packaging materials", "Carton manufacturing materials", "Maize", "Grains"],
    "contactPoint": {"@type": "ContactPoint", "email": EMAIL, "contactType": "sales", "areaServed": "NG", "availableLanguage": ["English"]}
}

def head(title, desc, path, ld=None, noindex=True, og_image='assets/images/og-image.jpg'):
    url = BASE + ('' if path == 'index.html' else path)
    lds = [ORG_LD] if path == 'index.html' else []
    if ld: lds += ld if isinstance(ld, list) else [ld]
    if path not in ('index.html', '404.html'):
        name = title.split(' | ')[0]
        lds.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": name, "item": url}]})
    ld_html = ''.join(f'\n<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    robots = '<meta name="robots" content="noindex, nofollow">  <!-- PREVIEW ONLY: delete this line at launch (see DOMAIN-SETUP.md) -->' if noindex else '<meta name="robots" content="noindex">'
    canon = '' if path == '404.html' else f'<link rel="canonical" href="{url}">\n'
    return f'''<!doctype html>
<html lang="en-NG">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{H.escape(title)}</title>
<meta name="description" content="{H.escape(desc)}">
{robots}
{canon}<meta name="theme-color" content="#08182D">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Lonar Trading Company Limited">
<meta property="og:locale" content="en_NG">
<meta property="og:title" content="{H.escape(title)}">
<meta property="og:description" content="{H.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}{og_image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Lonar Trading Company Limited: paper and packaging raw materials, Nigeria">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.ico" sizes="48x48">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<link rel="preload" href="assets/fonts/archivo-latin-1.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/inter-latin-3.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/fonts.css?v={ASSET_V}">
<link rel="stylesheet" href="assets/css/style.css?v={ASSET_V}">
<script>(function(d){{var c=" js";try{{if(matchMedia("(prefers-reduced-motion: reduce)").matches)c+=" still";if(sessionStorage.getItem("lonar-intro"))c+=" seen";if(sessionStorage.getItem("lonar-wipe")){{c+=" arrive";sessionStorage.removeItem("lonar-wipe")}}}}catch(e){{}}d.className+=c}})(document.documentElement);</script>
<script src="assets/js/motion.js?v={ASSET_V}" defer></script>
<script src="assets/js/main.js?v={ASSET_V}" defer></script>{ld_html}
</head>'''

def header(current, light=True):
    AC = ' aria-current="page"'
    links = ''.join(f'<li><a href="{h}"{AC if h == current else ""}>{t}</a></li>' for h, t in NAV)
    mlinks = ''.join(f'<li><a href="{h}" style="--i:{i}"{AC if h == current else ""}>{t}<small>0{i+1}</small></a></li>' for i, (h, t) in enumerate([('index.html', 'Home')] + NAV))
    return f'''<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header{' is-light' if light else ''}">
  <div class="wrap header-in">
    <a class="brand" href="index.html" aria-label="Lonar Trading Company Limited, home">
      <img class="on-dark" src="assets/images/brand/lonar-logo-light.svg" alt="" width="647" height="152">
      <img class="on-light" src="assets/images/brand/lonar-logo.svg" alt="" width="647" height="152">
    </a>
    <nav class="nav" aria-label="Main"><ul>{links}</ul></nav>
    <a class="btn btn--copper btn--sm header-cta" href="contact.html#quote">Request a Quote {ARROW}</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="mobile-menu"><span class="menu-label">Menu</span><span class="bars" aria-hidden="true"></span></button>
  </div>
</header>
<div class="mobile-menu" id="mobile-menu">
  <nav aria-label="Mobile"><ul class="primary">{mlinks}</ul></nav>
  <ul class="secondary">
    <li><a href="agriculture.html">Agricultural commodities</a></li>
    <li><a href="privacy.html">Privacy policy</a></li>
  </ul>
  <div class="mobile-menu-foot">
    <a class="btn btn--copper" href="contact.html#quote">Request a Quote {ARROW}</a>
    <a href="mailto:{EMAIL}">{EMAIL}</a>
  </div>
</div>'''

def footer_word():
    return f'<div class="foot-word" aria-hidden="true"><div class="wrap"><svg viewBox="-2 -2 484 76" fill="currentColor" focusable="false"><g transform="translate(0 70)"><path d="{G["lonar"][0]}"/></g></svg></div></div>'

def footer():
    return f'''<footer class="site-footer">
  <div class="wrap foot-top">
    <div class="foot-brand">
      <img src="assets/images/brand/lonar-logo-light.svg" alt="Lonar Trading Company Limited" width="647" height="152" loading="lazy">
      <p>A Nigerian trading and sourcing company supplying paper and paper-related raw materials to converters, printers, packaging and carton manufacturers, with a secondary activity in selected agricultural commodities.</p>
    </div>
    <div class="foot-col">
      <h2>Products</h2>
      <ul>
        <li><a href="products.html#paper-grades">Paper grades</a></li>
        <li><a href="products.html#kraftliner">Kraftliner</a></li>
        <li><a href="products.html#testliner">Testliner</a></li>
        <li><a href="products.html#white-top">White Top Testliner</a></li>
        <li><a href="products.html#fluting">Fluting paper</a></li>
        <li><a href="products.html#board">Packaging board &amp; materials</a></li>
        <li><a href="agriculture.html">Agricultural commodities</a></li>
      </ul>
    </div>
    <div class="foot-col">
      <h2>Company</h2>
      <ul>
        <li><a href="about.html">About Lonar</a></li>
        <li><a href="industries.html">Industries we serve</a></li>
        <li><a href="services.html">Services</a></li>
        <li><a href="contact.html">Contact</a></li>
        <li><a href="contact.html#quote">Request a Quote</a></li>
      </ul>
    </div>
    <div class="foot-col">
      <h2>Contact</h2>
      <ul>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><address>{'<br>'.join(ADDR_LINES)}</address></li>
        <!-- [CHECK] Opening hours: add a line here, e.g. <li>Mon–Fri, 8:30am–5pm</li> -->
        <!-- [CHECK] New Lonar phone: add <li><a href="tel:+234...">+234 ...</a></li> once the number is active -->
      </ul>
    </div>
  </div>
  {footer_word()}
  <div class="wrap foot-bottom">
    <p>&copy; <span data-year>2026</span> Lonar Trading Company Limited. {RC}. Registered in Nigeria.</p>
    <ul>
      <li><a href="privacy.html">Privacy policy</a></li>
      <li><a href="terms.html">Terms of use</a></li>
      <li><a href="sitemap.xml">Sitemap</a></li>
    </ul>
  </div>
</footer>'''

def cta(title='Tell us the grade. <em>We&rsquo;ll source the supply.</em>', text='Share the material, specification and quantity you need. We&rsquo;ll come back with a written quotation confirming grade, price and delivery terms.'):
    return f'''<section class="cta dark" aria-labelledby="cta-title">
  {flute('flute flute-bg', draw=False, amp=22, period=60, h=90)}
  <div class="wrap">
    <div data-reveal>
      <p class="label">Request a Quote</p>
      <h2 id="cta-title" class="mt-s">{title}</h2>
      <p>{text}</p>
    </div>
    <div class="btn-row" data-reveal style="--d:120">
      <a class="btn btn--copper" href="contact.html#quote">Request a Quote {ARROW}</a>
      <a class="btn btn--ghost-light" href="mailto:{EMAIL}">Email {EMAIL}</a>
    </div>
  </div>
</section>'''

def page(path, title, desc, body, current=None, light=True, ld=None):
    out = head(title, desc, path, ld) + '\n<body>\n' + header(current or path, light) + '\n<main id="main">\n' + body + '\n</main>\n' + footer() + '\n</body>\n</html>\n'
    open(f'{ROOT}/{path}', 'w').write(out)
    print('wrote', path, len(out))

def page_hero(crumb, title, lead, media=None):
    m = ''
    if media:
        m = f'<figure class="page-hero-media" data-reveal="img" data-parallax="50">{media}</figure>'
    return f'''<section class="page-hero" aria-labelledby="page-title">
  <div class="wrap">
    <nav class="crumbs hero-fade" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><span aria-current="page">{crumb}</span></nav>
    <h1 id="page-title" data-split>{title}</h1>
    <p class="lead hero-fade" style="--d:250">{lead}</p>
    {m}
  </div>
</section>'''

# Agricultural illustration (no photograph yet): maize kernels in gold line work
def agri_art(size=180):
    rows = []
    for r in range(9):
        y = 18 + r * 15
        off = 7 if r % 2 else 0
        n = 5 if r % 2 else 6
        for c in range(n):
            x = 34 + off + c * 14
            # taper the cob towards the top and bottom
            span = 1 - abs(r - 4) / 6
            cx = 90 + (x - 90) * (0.55 + 0.45 * span)
            rows.append(f'<rect x="{cx-5.5:.1f}" y="{y}" width="11" height="12" rx="5"/>')
    return (f'<svg viewBox="0 0 180 180" width="{size}" height="{size}" aria-hidden="true" focusable="false" style="width:72%;height:auto">'
            f'<g fill="none" stroke="#7E5C1E" stroke-width="1.3">{"".join(rows)}</g>'
            f'<path d="M90 160c-30-6-52-30-58-62M90 160c30-6 52-30 58-62" fill="none" stroke="#0A3D20" stroke-width="1.6"/>'
            f'<path d="M90 172V160" stroke="#0A3D20" stroke-width="1.6"/></svg>')


# ======================================================================
# v2: richer header, heroes and CTA (these override the versions above)
# ======================================================================
CHEV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'
REEL = '<img class="reel-bg" src="assets/images/reel.svg" alt="" aria-hidden="true" width="1000" height="1000" loading="lazy">'
GRAIN_ICON = ('<svg viewBox="0 0 40 40" fill="none" stroke="#E2A574" stroke-width="1.2" aria-hidden="true">'
              '<path d="M20 36V8"/><path d="M20 12c-4-1-6-4-6-7 4 1 6 4 6 7zM20 12c4-1 6-4 6-7-4 1-6 4-6 7z"/>'
              '<path d="M20 20c-4-1-7-4-7-8 4 1 7 4 7 8zM20 20c4-1 7-4 7-8-4 1-7 4-7 8z"/>'
              '<path d="M20 28c-4-1-7-4-7-8 4 1 7 4 7 8zM20 28c4-1 7-4 7-8-4 1-7 4-7 8z"/></svg>')

DD_PAPER = [('Kraftliner', 'kraftliner'), ('Testliner', 'testliner'), ('White Top Testliner', 'white-top'), ('Fluting paper', 'fluting')]
DD_BOARD = [('Packaging board', 'packaging-board'), ('Paperboard', 'paperboard'), ('Carton-making materials', 'carton-materials'), ('Corrugated materials', 'corrugated-materials')]

def header(current, light=False):
    AC = ' aria-current="page"'
    def li(h, t):
        if h == 'products.html':
            paper = ''.join(f'<li><a href="products.html#{a}">{n}<small>0{i+1}</small></a></li>' for i, (n, a) in enumerate(DD_PAPER))
            board = ''.join(f'<li><a href="products.html#{a}">{n}<small>0{i+5}</small></a></li>' for i, (n, a) in enumerate(DD_BOARD))
            feat = img("container-port", "", sizes="300px", default=640)
            return (f'<li class="has-dd"><a class="top" href="{h}"{AC if h == current else ""}>{t}{CHEV}</a>'
                    f'<div class="dd"><div class="wrap dd-in">'
                    f'<div class="dd-intro"><h2>Products</h2><p>Paper grades and packaging board, quoted to your specification.</p><a class="link" href="products.html"><span>Full catalogue</span>{ARROW}</a></div>'
                    f'<div><h2>Paper grades</h2><ul>{paper}</ul></div>'
                    f'<div><h2>Board &amp; materials</h2><ul>{board}</ul></div>'
                    f'<a class="dd-feature" href="agriculture.html">{feat}<span>Also: Agricultural commodities &rarr;</span></a>'
                    f'</div></div></li>')
        return f'<li><a class="top" href="{h}"{AC if h == current else ""}>{t}</a></li>'
    links = ''.join(li(h, t) for h, t in NAV)
    mlinks = ''
    for i, (h, t) in enumerate([('index.html', 'Home')] + NAV):
        sub = ''
        if h == 'products.html':
            sub = '<div class="sub">' + ''.join(f'<a href="products.html#{a}">{n}</a>' for n, a in DD_PAPER + DD_BOARD[:2]) + '</div>'
        mlinks += f'<li><a href="{h}" style="--i:{i}"{AC if h == current else ""}>{t}<small>0{i+1}</small></a>{sub}</li>'
    lt = ' is-light' if light else ''
    return (f'<a class="skip-link" href="#main">Skip to content</a>\n'
            f'<header class="site-header{lt}">\n  <div class="wrap header-in">\n'
            f'    <a class="brand" href="index.html" aria-label="Lonar Trading Company Limited, home">\n'
            f'      <img class="on-dark" src="assets/images/brand/lonar-logo-light.svg" alt="" width="647" height="152">\n'
            f'      <img class="on-light" src="assets/images/brand/lonar-logo.svg" alt="" width="647" height="152">\n    </a>\n'
            f'    <nav class="nav" aria-label="Main"><ul>{links}</ul></nav>\n'
            f'    <a class="btn btn--copper btn--sm header-cta" href="contact.html#quote">Request a Quote {ARROW}</a>\n'
            f'    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="mobile-menu"><span class="menu-label">Menu</span><span class="bars" aria-hidden="true"></span></button>\n'
            f'  </div>\n</header>\n'
            f'<div class="mobile-menu" id="mobile-menu">\n  {REEL}\n'
            f'  <nav aria-label="Mobile"><ul class="primary">{mlinks}</ul></nav>\n'
            f'  <ul class="secondary sub"><li><a href="agriculture.html">Agricultural commodities</a></li><li><a href="privacy.html">Privacy</a></li><li><a href="terms.html">Terms</a></li></ul>\n'
            f'  <div class="mobile-menu-foot">\n    <a class="btn btn--copper" href="contact.html#quote">Request a Quote {ARROW}</a>\n'
            f'    <a href="mailto:{EMAIL}">{EMAIL}</a>\n  </div>\n</div>')

def cta(title='Tell us the grade. <em>We&rsquo;ll source the supply.</em>', text='Share the material, specification and quantity you need. We&rsquo;ll come back with a written quotation confirming grade, price and delivery terms.', photo='paper-sheets-layers'):
    bg = img(photo, '', sizes='100vw', default=1600)
    return (f'<section class="cta" aria-labelledby="cta-title">\n'
            f'  <div class="bg parallax" data-parallax="60">{bg}</div>\n  {REEL}\n'
            f'  <div class="wrap cta-in">\n    <div>\n'
            f'      <p class="label" data-keep style="color:var(--copper-light)">Request a Quote</p>\n'
            f'      <h2 id="cta-title" class="mt-s" data-split="keep">{title}</h2>\n'
            f'      <p data-reveal style="--d:200">{text}</p>\n    </div>\n'
            f'    <div data-reveal style="--d:300">\n      <div class="btn-row">\n'
            f'        <a class="btn btn--copper" href="contact.html#quote">Request a Quote {ARROW}</a>\n'
            f'        <a class="btn btn--ghost-light" href="products.html">View products</a>\n      </div>\n'
            f'      <span class="alt">Or email <a href="mailto:{EMAIL}">{EMAIL}</a></span>\n    </div>\n  </div>\n</section>')

def page_hero(crumb, title, lead, media=None, short=False):
    bg = f'<div class="bg parallax" data-parallax="70">{media}</div>' if media else ''
    sh = ' page-hero--short' if short else ''
    return (f'<section class="page-hero grain{sh}" aria-labelledby="page-title">\n  {bg}{REEL}\n'
            f'  <div class="wrap page-hero-in">\n'
            f'    <nav class="crumbs hero-fade" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><span aria-current="page">{crumb}</span></nav>\n'
            f'    <h1 id="page-title" data-split>{title}</h1>\n'
            f'    <p class="lead hero-fade" style="--d:300">{lead}</p>\n  </div>\n</section>')

_old_footer = footer
def footer():
    return _old_footer().replace('<li><a href="sitemap.xml">Sitemap</a></li>',
        f'<li><a href="sitemap.xml">Sitemap</a></li><li><a class="to-top" href="#main">Back to top {ARROW}</a></li>')

def page(path, title, desc, body, current=None, light=False, ld=None, pre=''):
    out = head(title, desc, path, ld) + '\n<body>\n' + pre + header(current or path, light) + '\n<main id="main">\n' + body + '\n</main>\n' + footer() + '\n</body>\n</html>\n'
    open(f'{ROOT}/{path}', 'w').write(out)
    print('wrote', path, len(out))


# ======================================================================
# v3 helpers
# ======================================================================
MARK_PATHS = ('<path d="M123 85 L247 25 L247 226 C205 243 160 268 123 296Z"/>'
              '<path d="M350 198 L458 255 C320 262 178 312 70 452 L33 507 C70 375 195 255 350 198Z"/>'
              '<path d="M478 273 L407 355 Q401 362 392 362 C262 366 150 404 72 470 L40 506 C118 378 280 298 478 273Z"/>'
              '<path d="M490 386 L433 435 Q427 441 418 441 C292 441 170 456 82 494 L46 514 C140 438 300 398 490 386Z"/>')
_sw = [0]
def swoosh(top='#08182D', bottom='#F6F2EA', light_lines=False):
    _sw[0] += 1; gid = 'swg%d' % _sw[0]
    nv = 'rgba(255,255,255,.28)' if light_lines else 'rgba(12,37,65,.3)'
    return ('<svg class="swoosh" data-reveal="fade" viewBox="0 0 1440 120" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
            f'<defs><linearGradient id="{gid}" x1="0" x2="1"><stop offset="0" stop-color="#B36E3B"/><stop offset=".55" stop-color="#E7A877"/><stop offset="1" stop-color="#C98552"/></linearGradient></defs>'
            f'<rect width="1440" height="120" fill="{bottom}"/>'
            f'<path fill="{top}" d="M0 0H1440V10C1040 18 520 48 0 112Z"/>'
            f'<path pathLength="1" style="fill:none;stroke:url(#{gid});stroke-width:2;vector-effect:non-scaling-stroke" class="s-cu" d="M0 120C520 58 1040 28 1440 20"/>'
            f'<path pathLength="1" style="fill:none;stroke:{nv};stroke-width:1;vector-effect:non-scaling-stroke" class="s-nv" d="M0 128C520 70 1040 40 1440 32"/></svg>')

def cta(title='Tell us the grade.<br>We&rsquo;ll source <em>the supply.</em>', text='Share the material, specification and quantity you need. We&rsquo;ll come back with a written quotation confirming grade, price and delivery terms.', photo='cargo-ship-sunset'):
    bg = img(photo, '', sizes='100vw', default=1600)
    return (f'<section class="cta" id="enquire" aria-labelledby="cta-title">\n'
            f'  <div class="bg parallax" data-parallax="80">{bg}</div>\n  {REEL}\n'
            f'  <div class="wrap cta-in">\n    <div>\n'
            f'      <p class="label" data-keep style="color:var(--copper-light)">Request a Quote</p>\n'
            f'      <h2 id="cta-title" class="mt-s" data-split="keep">{title}</h2>\n'
            f'      <p data-reveal style="--d:200">{text}</p>\n    </div>\n'
            f'    <div class="cta-actions" data-reveal style="--d:300">\n'
            f'      <a class="btn-orb" href="contact.html#quote" data-magnetic=".35">Request<br>a Quote{ARROW}</a>\n'
            f'      <div><a class="btn btn--ghost-light" href="products.html">View products</a>\n'
            f'      <span class="alt">Or email <a href="mailto:{EMAIL}">{EMAIL}</a></span></div>\n    </div>\n  </div>\n</section>')


# ======================================================================
# v6 (Playbook refresh): output filter applied to every page
#  - eyebrow labels only where marked data-keep (max ~1 per 3 sections, Playbook 3.5)
#  - no decorative category numerals
#  - motion restraint: body text simply appears; headings split only where data-split is kept
# ======================================================================
import re as _re
def tidy(html):
    html = _re.sub(r'\s*<p class="label"(?![^>]*data-keep)[^>]*>.*?</p>', '', html, flags=_re.S)
    html = _re.sub(r'\s*<span class="cat-big"[^>]*>.*?</span>', '', html)
    # paragraphs, button rows and plain wrappers no longer fade in (Playbook 7.5: 2-4 reveal moments per page)
    html = _re.sub(r'(<p\b[^>]*?) data-reveal(?:="[^"]*")?', r'\1', html)
    html = _re.sub(r'(<div class="btn-row[^"]*"[^>]*?) data-reveal(?:="[^"]*")?', r'\1', html)
    html = _re.sub(r'(<ul class="chips"[^>]*?) data-reveal(?:="[^"]*")?', r'\1', html)
    # section headings: no line-split except where data-split="keep"
    html = _re.sub(r'(<h2\b[^>]*?) data-split(?=[\s>])(?!=)', r'\1', html)
    html = html.replace('data-split="keep"', 'data-split')
    return html

_page_v5 = page
def page(path, title, desc, body, current=None, light=False, ld=None, pre=''):
    out = head(title, desc, path, ld) + '\n<body>\n' + pre + header(current or path, light) + '\n<main id="main">\n' + tidy(body) + '\n</main>\n' + footer() + '\n</body>\n</html>\n'
    open(f'{ROOT}/{path}', 'w').write(out)
    print('wrote', path, len(out))
