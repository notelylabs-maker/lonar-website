import re
RAIL='''<nav class="rail" aria-label="Page sections"><ol>
  <li><a href="#intro"><span>Who we are</span><i></i></a></li>
  <li><a href="#paper"><span>Paper first</span><i></i></a></li>
  <li><a href="#products"><span>Products</span><i></i></a></li>
  <li><a href="#anatomy"><span>Inside a box</span><i></i></a></li>
  <li><a href="#chain"><span>Supply chain</span><i></i></a></li>
  <li><a href="#industries"><span>Industries</span><i></i></a></li>
  <li><a href="#process"><span>How we work</span><i></i></a></li>
  <li><a href="#why"><span>Why Lonar</span><i></i></a></li>
  <li><a href="#agri"><span>Agriculture</span><i></i></a></li>
  <li><a href="#enquire"><span>Enquire</span><i></i></a></li>
</ol></nav>
'''
from common import *
import visuals
from urllib.parse import quote

SLIDES = [
    ('paper-reels-warehouse', 'Paper reels'),
    ('kraft-rolls-green', 'Kraft papers'),
    ('corrugated-board-edges', 'Corrugated board'),
    ('container-port', 'Freight &amp; trade'),
]

SHOWCASE = [
    ('kraftliner', 'Kraftliner', 'Virgin-fibre liner for burst strength and moisture resistance in heavy-duty and export cartons.', 'kraft-rolls-green', 'Paper grade'),
    ('testliner', 'Testliner', 'Recycled-fibre liner: the economical everyday choice for general-purpose corrugated cartons.', 'kraft-roll-unwound', 'Paper grade'),
    ('white-top', 'White Top Testliner', 'A bright, printable white surface for branded and shelf-ready packaging.', 'paper-reel-white', 'Paper grade'),
    ('fluting', 'Fluting paper', 'The corrugating medium: the wave between the liners that gives board its rigidity.', 'corrugated-roll', 'Paper grade'),
    ('packaging-board', 'Packaging board &amp; paperboard', 'Folding boxboard, coated, solid and grey board for cartons, rigid boxes, tubes and partitions.', 'board-sheets-stack', 'Board'),
    ('carton-materials', 'Carton &amp; corrugated materials', 'Liner and fluting matched to the board construction and carton style you produce.', 'forklift-board-warehouse', 'Materials'),
]

ICONS = [
  '<path pathLength="1" d="M4 28V15l7 4v-4l7 4v-4l7 4V6h3v22z"/><path pathLength="1" d="M3 28h26"/>',
  '<path pathLength="1" d="M5 26C11 19 18 13 27 9"/><path pathLength="1" d="M21 8h6v6"/><path pathLength="1" d="M5 20C10 15 15 12 21 10"/>',
  '<circle pathLength="1" cx="14" cy="16" r="9"/><circle pathLength="1" cx="14" cy="16" r="3"/><path pathLength="1" d="M14 25h15"/>',
  '<path pathLength="1" d="M5 11l11-6 11 6v12l-11 6-11-6z"/><path pathLength="1" d="M5 11l11 6 11-6M16 17v12"/>',
  '<path pathLength="1" d="M6 12h20l-2 15H8z"/><path pathLength="1" d="M11 12a5 5 0 0 1 10 0"/>',
]

CHAIN = [
    ('Source', 'Paper mills &amp; suppliers', 'Produce liner, fluting and board grades in parent reels and sheets.', 'paper-reels-warehouse', False),
    ('Trade', 'Lonar', 'Sources the right grade, agrees specification and terms in writing, and coordinates supply between mill and buyer.', 'container-port', True),
    ('Convert', 'Converters &amp; corrugators', 'Combine liner and fluting into corrugated board, or slit and sheet reels.', 'paper-reel-machine', False),
    ('Make', 'Carton makers &amp; printers', 'Print, cut, crease and glue board into cartons and packaging.', 'printing-press-sheets', False),
    ('Use', 'Brands &amp; producers', 'Pack, store and ship their goods to market in that packaging.', 'packaging-worker-board', False),
]

INDUSTRIES = [
    ('corrugated', 'Corrugated packaging', 'Liner and fluting reels for single-, double- and triple-wall board.', 'corrugated-board-edges', 'Edges of corrugated board showing the fluted layer'),
    ('cartons', 'Carton manufacturing', 'Packaging board and liners for printed and plain cartons.', 'packaging-worker-board', 'Worker handling board in a packaging plant'),
    ('converting', 'Paper converting', 'Parent reels in the grades and widths your lines are set up for.', 'paper-reel-machine', 'Paper reel mounted on a converting machine'),
    ('printing', 'Printing', 'Bright white-top and coated board surfaces that print cleanly.', 'printing-press-sheets', 'Printed sheets running through a printing press'),
    ('packaging', 'Packaging production', 'Paperboard for tubes, cores, partitions and rigid boxes.', 'paper-tubes-stack', 'Stacked paper tubes and cores'),
]

def flute_path(x0, x1, mid, amp, period):
    d = f'M{x0} {mid}'
    x = x0
    first = True
    while x < x1:
        if first:
            d += f' Q{x + period/4} {mid - 2*amp} {x + period/2} {mid}'
            first = False
        else:
            d += f' T{x + period/2} {mid}'
        x += period / 2
    return d

def anatomy_svg():
    x0, x1 = 30, 540
    top_y, bot_y, t = 64, 300, 24
    mid = (top_y + t + bot_y) / 2
    amp = (bot_y - (top_y + t)) / 2
    fl = flute_path(x0, x1, mid, amp, 84)
    return f'''<svg class="board-svg" viewBox="0 0 820 370" role="img" aria-labelledby="board-t board-d">
  <title id="board-t">Cross-section of single-wall corrugated board</title>
  <desc id="board-d">An outer liner on top, a wave of fluting in the middle, and an inner liner underneath.</desc>
  <rect class="liner liner--bot" data-layer="bottom" x="{x0}" y="{bot_y}" width="{x1-x0}" height="{t}"/>
  <path class="flutes" data-layer="flute" pathLength="1" d="{fl}"/>
  <rect class="liner liner--top" data-layer="top" x="{x0}" y="{top_y}" width="{x1-x0}" height="{t}"/>
  <g class="lbl" data-layer="top"><line x1="{x1-20}" y1="{top_y+12}" x2="600" y2="40"/><circle cx="{x1-20}" cy="{top_y+12}" r="4"/><line x1="600" y1="40" x2="800" y2="40"/><text x="604" y="30">Outer liner</text></g>
  <g class="lbl" data-layer="flute"><line x1="{x1-48}" y1="{mid}" x2="600" y2="{mid}"/><circle cx="{x1-48}" cy="{mid}" r="3.5"/><line x1="600" y1="{mid}" x2="800" y2="{mid}"/><text x="604" y="{mid-10}">Fluting</text></g>
  <g class="lbl" data-layer="bottom"><line x1="{x1-20}" y1="{bot_y+12}" x2="600" y2="350"/><circle cx="{x1-20}" cy="{bot_y+12}" r="4"/><line x1="600" y1="350" x2="800" y2="350"/><text x="604" y="340">Inner liner</text></g>
</svg>'''

def anatomy_section(head_level='h2'):
    return f'''<section class="section dark" id="anatomy" aria-labelledby="anat-title">
  <div class="wrap anatomy">
    <div>
      <p class="label" data-reveal>Inside a box</p>
      <{head_level} id="anat-title" class="mt-s" data-split>Three layers.<br><em>Every one, a grade we supply.</em></{head_level}>
      <p class="lead mt-s" data-reveal>Almost every shipping carton is made of corrugated board: liners with a fluted wave between them. Switch the board type, take it apart, or choose a layer to see which grades go where.</p>
      <div class="board-ctrl" data-reveal role="group" aria-label="Board view">
        <div class="seg"><button type="button" data-wall="single" aria-pressed="true">Single wall</button><button type="button" data-wall="double" aria-pressed="false">Double wall</button></div>
        <button type="button" class="tog" data-explode aria-pressed="true"><span class="tog-k" aria-hidden="true"></span>Exploded view</button>
      </div>
      <div class="layer-btns" data-stagger="80" role="group" aria-label="Board layers">
        <button class="layer-btn" type="button" data-target="top" aria-pressed="false"><span class="sw" aria-hidden="true"></span><strong>Outer liner</strong><span>Kraftliner for strength, or White Top Testliner for a printable face.</span></button>
        <button class="layer-btn" type="button" data-target="flute" aria-pressed="false"><span class="sw" aria-hidden="true"></span><strong>Fluting</strong><span>The corrugating medium that gives board its thickness and crush resistance.</span></button>
        <button class="layer-btn dw-only" type="button" data-target="middle" aria-pressed="false"><span class="sw" aria-hidden="true"></span><strong>Middle liner</strong><span>Double-wall board only: a liner between two fluting layers for extra strength.</span></button>
        <button class="layer-btn" type="button" data-target="bottom" aria-pressed="false"><span class="sw" aria-hidden="true"></span><strong>Inner liner</strong><span>Testliner or kraftliner, chosen for the performance the box needs.</span></button>
      </div>
    </div>
    <figure class="board-fig" data-reveal="fade">
      {visuals.board3d()}
      <figcaption class="board-cap">Illustration, not to scale.</figcaption>
    </figure>
  </div>
</section>'''

def run():
    slides = ''.join(f'<figure class="{"on" if i == 0 else ""}">{img(p, "", sizes="100vw", eager=(i == 0), default=1600)}</figure>' for i, (p, _) in enumerate(SLIDES))
    tabs = ''.join(f'<button class="slide-tab{" on" if i == 0 else ""}" type="button" data-slide="{i}" aria-label="Show photo {i+1}: {re.sub("&amp;", "and", c)}"><b>0{i+1}</b>{c}</button>' for i, (_, c) in enumerate(SLIDES))
    marquee_words = ['Kraftliner', '<em>Testliner</em>', 'White Top Testliner', '<em>Fluting</em>', 'Packaging board', '<em>Paperboard</em>', 'Carton materials', '<em>Maize &amp; grains</em>']
    mq = ''.join(f'<span>{w}<i></i></span>' for w in marquee_words)
    sc_imgs = ''.join(img(p, '', sizes='(min-width: 960px) 46vw, 1px', default=1080, cls=('on' if i == 0 else '')) for i, (_, _, _, p, _) in enumerate(SHOWCASE))
    sc_items = ''.join(f'''
        <li class="sc-item{" on" if i == 0 else ""}" data-i="{i}" data-cap="{k}">
          <a href="products.html#{a}"><span class="num">0{i+1}</span><span class="t" data-cursor="View">{t}</span><span class="ar">{ARROW}</span><span class="d">{d}</span>
          <span class="thumb">{img(p, '', sizes='(max-width: 959px) 92vw, 1px', default=640)}</span></a>
        </li>''' for i, (a, t, d, p, k) in enumerate(SHOWCASE))
    chain_bg = ''.join(img(p, '', sizes='100vw', default=1080, cls=('on' if i == 0 else '')) for i, (_, _, _, p, _) in enumerate(CHAIN))
    chain_items = ''.join(f'''
          <li class="chain-stage{" is-lonar" if lon else ""}{" on" if i == 0 else ""}" data-i="{i}"><svg class="chain-ico" viewBox="0 0 32 32" aria-hidden="true">{ICONS[i]}</svg><span class="k">0{i+1} · {k}</span><h3>{t}</h3><p>{d}</p>{'<span class="badge">The trading link</span>' if lon else ''}</li>''' for i, (k, t, d, _, lon) in enumerate(CHAIN))
    gal = ''.join(f'''
      <a class="g-card" href="industries.html#{a}" data-cursor="View">{img(p, alt, sizes='(min-width: 1024px) 30vw, 80vw')}<span class="n">0{i+1}</span><span class="in"><h3>{t}</h3><p>{d}</p><span class="go">Explore {ARROW}</span></span></a>''' for i, (a, t, d, p, alt) in enumerate(INDUSTRIES))

    pre = '''<div class="intro-curtain" aria-hidden="true"><svg viewBox="20 20 480 500"><defs><linearGradient id="icg" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#B36E3B"/><stop offset=".55" stop-color="#E7A877"/><stop offset="1" stop-color="#C98552"/></linearGradient></defs><g fill="#FFFFFF">'''+MARK_PATHS.replace('<path d="M350','<path fill="url(#icg)" d="M350')+'''</g></svg></div>
'''
    body = f'''
<!-- ============ HERO ============ -->
<section class="hero grain" aria-labelledby="hero-title">
  <div class="hero-slides" aria-hidden="true">{slides}</div>
  <div class="hero-shade" aria-hidden="true"></div>
  <div class="hero-glow" aria-hidden="true"></div>
  {REEL.replace(' loading="lazy"', '')}
  <div class="wrap hero-in">
    <p class="label hero-fade" style="color:var(--copper-light)">Paper &amp; packaging raw materials · Nigeria</p>
    <h1 id="hero-title" data-split>Paper and board,<br>sourced for <b>Nigeria&rsquo;s</b><br><em>packaging industry.</em></h1>
    <p class="lead hero-fade" style="--d:420">Lonar Trading Company Limited supplies kraftliner, testliner, white top testliner, fluting paper and packaging board to converters, printers, packaging producers and carton manufacturers.</p>
    <div class="btn-row hero-fade" style="--d:560">
      <a class="btn btn--copper" href="contact.html#quote">Request a Quote {ARROW}</a>
      <a class="btn btn--ghost-light" href="products.html">View products</a>
    </div>
  </div>
  <div class="hero-bar hero-fade" style="--d:700">
    <div class="wrap">{tabs}<a class="scroll-cue" href="#intro">Scroll<i></i></a></div>
  </div>
</section>

<div class="marquee" aria-hidden="true"><div class="marquee-skew"><div class="marquee-track">{mq}{mq}</div></div></div>
{swoosh()}

<!-- ============ INTRODUCTION ============ -->
<section class="section" id="intro" aria-labelledby="intro-title">
  <div class="wrap intro">
    <div>
      <p class="label" data-reveal>Who we are</p>
      <h2 id="intro-title" class="sr-only">Who we are</h2>
      <p class="statement mt-m" data-scrub>Lonar is a Nigerian trading and sourcing company. Our focus is paper and paper-related raw materials: the liners, fluting and board that the country&rsquo;s converters, printers and carton makers turn into packaging.</p>
      <dl class="facts" data-stagger="90">
        <div><dt>What we do</dt><dd>Source and trade paper grades and packaging board, to specification</dd></div>
        <div><dt>Who we serve</dt><dd>Converters, printers, packaging and carton manufacturers</dd></div>
        <div><dt>Also</dt><dd>Selected agricultural commodities, including maize</dd></div>
      </dl>
      <p class="mt-m" data-reveal><a class="link" href="about.html"><span>About Lonar</span>{ARROW}</a></p>
    </div>
    <div class="intro-media" data-reveal="fade">
      <figure class="a parallax" data-parallax="40">{img('kraft-roll-close', 'Close-up of a rolled kraft paper reel', sizes='(min-width: 960px) 36vw, 80vw')}</figure>
      <figure class="b" data-reveal="img" style="--d:200">{img('paper-sheets-corner', 'Stacked paper sheets seen at the corner', sizes='(min-width: 960px) 18vw, 42vw', default=640)}</figure>
    </div>
  </div>
</section>


<!-- ============ EXPANDING IMAGE MOMENT ============ -->
<section class="expand" id="focus" aria-labelledby="exp-title">
  <div class="expand-pin">
    <figure class="expand-media" aria-hidden="true">{img('paper-reels-warehouse', '', sizes='100vw', default=1280)}<span class="expand-shade"></span></figure>
    <p class="expand-cap" aria-hidden="true">Paper. Board. Packaging.</p>
    <div class="expand-text">
      <p class="k">Paper &amp; packaging raw materials</p>
      <h2 id="exp-title"><span>Specialists in <em>paper.</em></span><span>Partners in packaging.</span></h2>
    </div>
  </div>
</section>

<!-- ============ PAPER FIRST ============ -->
<section class="paper-first dark grain" id="paper" aria-labelledby="pf-title">
  <figure class="pf-media parallax" data-parallax="60">{img('forklift-board-warehouse', 'Stacks of board in a warehouse', sizes='(min-width: 960px) 50vw, 100vw', default=1600)}<span class="pf-inset" data-reveal="img" style="--d:250">{img('brown-paper-stack', '', sizes='(min-width: 960px) 18vw, 36vw', default=640)}</span><span class="tag"><b>01</b><span>Primary business</span></span></figure>
  <div class="pf-body">
    <span class="pf-word" aria-hidden="true">Paper</span>
    <p class="label" data-reveal>Our business</p>
    <h2 id="pf-title" data-split>Paper first.<br><b>Focused</b> <em>by design.</em></h2>
    <p class="lead" data-reveal>We deliberately do not trade everything. Paper and packaging raw materials are our core business, and the focus of everything we do.</p>
    <ul class="pf-list" role="list" data-stagger="90">
      <li><a href="products.html#paper-grades"><span class="num">01</span>Paper grades: liners &amp; fluting {ARROW}</a></li>
      <li><a href="products.html#board"><span class="num">02</span>Packaging board &amp; paperboard {ARROW}</a></li>
      <li><a href="products.html#carton-materials"><span class="num">03</span>Carton &amp; corrugated materials {ARROW}</a></li>
    </ul>
    <div class="agri-strip" data-reveal>
      <span class="ico">{GRAIN_ICON}</span>
      <p><span class="k">Secondary activity</span><strong>Agricultural commodities</strong>Maize and selected grains for commercial buyers.</p>
      <a class="link" href="agriculture.html"><span>Learn more</span>{ARROW}</a>
    </div>
  </div>
</section>

<!-- ============ PRODUCT SHOWCASE ============ -->
<section class="section" id="products" aria-labelledby="products-title">
  <div class="wrap">
    <div class="section-head section-head--split">
      <div><p class="label" data-reveal>Products</p><h2 id="products-title" class="mt-s" data-split>The grades behind<br>every corrugated box.</h2></div>
      <p class="lead" data-reveal>Liners form the faces of the board, fluting forms the wave between them, and board grades carry print and structure. Every grade is quoted to your specification.</p>
    </div>
    <div class="showcase">
      <div class="sc-frame" aria-hidden="true" data-cursor="View">{sc_imgs}<div class="sc-cap"><span class="n">01</span><span class="t"><span class="sc-name">{SHOWCASE[0][1]}</span><small class="sc-kind">{SHOWCASE[0][4]}</small></span></div></div>
      <div>
        <ol class="sc-list" role="list">{sc_items}
        </ol>
        <div class="btn-row mt-m" data-reveal><a class="btn" href="products.html">Full product catalogue {ARROW}</a><a class="btn btn--ghost" href="contact.html#quote">Enquire about a grade</a></div>
      </div>
    </div>
  </div>
</section>

{anatomy_section()}

<!-- ============ SUPPLY CHAIN (pinned scroll story) ============ -->
<section class="chain-sec" id="chain" aria-labelledby="chain-title">
  <div class="chain-pin">
    <div class="chain-bg" aria-hidden="true">{chain_bg}</div>
    <div class="wrap chain-inner">
      <div class="chain-head">
        <p class="label" style="color:var(--copper-light)">Where we fit</p>
        <h2 id="chain-title" data-split style="color:var(--on-dark)">Between the mill and<br><em style="color:var(--copper-light)">the production line.</em></h2>
        <p class="lead" style="color:var(--on-dark-muted)">Paper passes through several hands before it becomes a box on a shelf. Lonar works at the trading link: matching what mills and suppliers produce with what converters and manufacturers need.</p>
      </div>
      <div class="chain-progress" aria-hidden="true"><b class="cp-n">01</b>/ 05</div>
      <div class="chain-track">
        <div class="chain-line" aria-hidden="true"><i></i><b></b></div>
        <ol class="chain-stages">{chain_items}
        </ol>
      </div>
    </div>
  </div>
</section>

<!-- ============ INDUSTRIES (gallery) ============ -->
<section class="section" id="industries" aria-labelledby="ind-title" style="overflow:hidden">
  <div class="wrap gallery-head">
    <div><p class="label" data-reveal>Industries we serve</p><h2 id="ind-title" class="mt-s" data-split>Built around paper<br>and packaging.</h2></div>
    <div class="gal-ctrl" data-reveal>
      <button class="prev" type="button" aria-label="Previous industries" aria-controls="ind-gallery">{ARROW}</button>
      <button class="next" type="button" aria-label="Next industries" aria-controls="ind-gallery">{ARROW}</button>
    </div>
  </div>
  <div class="gallery" id="ind-gallery" tabindex="0" aria-label="Industries, scroll sideways" data-reveal="fade">{gal}
  </div>
  <div class="wrap"><div class="gal-progress" aria-hidden="true"><i></i></div></div>
</section>

<!-- ============ HOW WE WORK ============ -->
<section class="section white" id="process" aria-labelledby="how-title">
  <div class="wrap">
    <div class="section-head section-head--split">
      <div><p class="label" data-reveal>How Lonar works</p><h2 id="how-title" class="mt-s" data-split>From requirement<br>to <em>confirmed supply.</em></h2></div>
      <p class="lead" data-reveal>A straightforward, written process, so you know exactly what you are buying before you commit.</p>
    </div>
    <ol class="process">
      <li data-reveal><span class="tick" aria-hidden="true"></span><h3>Tell us your requirement</h3><p>The grade, basis weight (GSM), reel width or sheet size, quantity and delivery location.</p></li>
      <li data-reveal style="--d:120"><span class="tick" aria-hidden="true"></span><h3>We source and match</h3><p>We identify suitable material and check it against your specification and application.</p></li>
      <li data-reveal style="--d:240"><span class="tick" aria-hidden="true"></span><h3>You receive a written quotation</h3><p>Grade, specification, quantity, price, delivery terms and timing, confirmed in writing.</p></li>
      <li data-reveal style="--d:360"><span class="tick" aria-hidden="true"></span><h3>We coordinate the order</h3><p>Once you confirm, we coordinate with the supplier through to delivery on the agreed terms.</p></li>
    </ol>
    <div class="btn-row mt-l" data-reveal><a class="btn btn--copper" href="contact.html#quote">Discuss your requirements {ARROW}</a></div>
  </div>
</section>

<!-- ============ WHY LONAR ============ -->
<section class="section dark why grain" id="why" aria-labelledby="why-title">
  {REEL}
  <div class="wrap">
    <div class="section-head section-head--split">
      <div><p class="label" data-reveal>Why work with Lonar</p><h2 id="why-title" class="mt-s" data-split>A focused partner<br>for <em>paper buyers.</em></h2></div>
      <p class="lead" data-reveal>Six principles that shape how we work with every customer and supplier.</p>
    </div>
    <div class="principles" data-stagger="70">
      <div data-reveal><span class="num">01</span><h3>Specialist focus</h3><p>Paper and packaging materials are our core business, not one line among hundreds.</p></div>
      <div data-reveal style="--d:80"><span class="num">02</span><h3>Specification-led</h3><p>We work from your grade, GSM and size requirements, and confirm them in writing.</p></div>
      <div data-reveal><span class="num">03</span><h3>Clear quotations</h3><p>Price, quantity, delivery terms and timing set out plainly for each order.</p></div>
      <div data-reveal style="--d:80"><span class="num">04</span><h3>Commercial flexibility</h3><p>Orders shaped around your production, whether one-off or recurring.</p></div>
      <div data-reveal><span class="num">05</span><h3>Integrity</h3><p>Honest, transparent dealings with customers and suppliers, guided by our core values.</p></div>
      <div data-reveal style="--d:80"><span class="num">06</span><h3>Long-term relationships</h3><p>We aim to be a dependable, repeat partner for the businesses we supply.</p></div>
    </div>
  </div>
</section>

<!-- ============ AGRICULTURAL COMMODITIES ============ -->
<section class="agri2" id="agri" aria-labelledby="agri-title">
  <div class="wrap agri2-in">
    <div class="agri2-media">
      <figure class="a" data-reveal="img">{img('maize-sacks', 'Maize kernels in open jute sacks', sizes='(min-width: 900px) 30vw, 70vw', default=640)}</figure>
      <figure class="b" data-reveal="img" style="--d:200">{img('maize-kernels', 'Close-up of dried yellow maize kernels', sizes='(min-width: 900px) 20vw, 46vw', default=640)}</figure>
    </div>
    <div class="copy">
      <p class="tagline"><b>02</b> Secondary activity</p>
      <h2 id="agri-title" data-split>Agricultural<br>commodities.</h2>
      <p class="muted" data-reveal>Alongside our main paper business, Lonar sources and trades maize and selected grains for commercial buyers such as feed mills and food processors.</p>
      <ul class="chips" data-stagger="80"><li><a href="contact.html?product=Maize#quote">Maize</a></li><li><a href="contact.html?product=Selected%20grains#quote">Selected grains</a></li></ul>
      <p data-reveal><a class="link" href="agriculture.html"><span>Agricultural commodities</span>{ARROW}</a></p>
    </div>
  </div>
</section>

{swoosh(top='#ECE6DA', bottom='#050F1D', light_lines=True)}

{cta()}
'''
    page('index.html',
         'Lonar Trading Company | Paper & Packaging Raw Materials, Nigeria',
         'Nigerian trading and sourcing company supplying kraftliner, testliner, white top testliner, fluting paper and packaging board to converters, printers and carton manufacturers.',
         body, light=False, pre=pre+RAIL)

if __name__ == '__main__':
    run()
