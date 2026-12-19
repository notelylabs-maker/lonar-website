"""Home page, chapter edition (Dec 2026): 2D take on the reference videos.
Dark stage, giant wordmark behind one object, one idea per chapter, colour worlds."""
from common import *
import visuals, objects, objects2 as O2
from home import SLIDES, INDUSTRIES, anatomy_svg  # noqa

CHAPTERS = [
    # id, world, word, headline, copy, object, product anchor
    ('kraftliner', 'kraft', 'Kraftliner', 'Built to carry weight.',
     'Virgin-fibre liner with high burst strength and moisture resistance, for heavy-duty, export and fresh-produce cartons.',
     ('main', O2.reel('kraft','ck',label='KRAFTLINER',seed=11), O2.board_stack('bk'), ['Virgin kraft fibre','High burst strength','Moisture resistant']), 'kraftliner'),
    ('testliner', 'stone', 'Testliner', 'The everyday liner.',
     'Recycled-fibre liner: the economical choice for general-purpose cartons and inner liners.',
     ('main', O2.reel('test','ct',label='TESTLINER',seed=12), O2.board_stack('bt', 6), ['Recycled fibre','Economical','General-purpose cartons']), 'testliner'),
    ('whitetop', 'paper', 'White Top', 'A face made for print.',
     'White Top Testliner gives branded and shelf-ready boxes a bright, clean printing surface.',
     ('main', O2.reel('white','cw',label='WHITE TOP TESTLINER',seed=13), O2.carton('cc'), ['Bright white surface','Clean print','Shelf-ready boxes']), 'white-top'),
    ('fluting', 'copper', 'Fluting', 'The wave that holds it up.',
     'The corrugating medium between the liners. It gives board its thickness and crush resistance.',
     ('main', O2.corrugated_roll('cr'), O2.board_piece('cp', 150), ['Corrugating medium','Thickness','Crush resistance']), 'fluting'),
]

FAQ = [
    ('Do you manufacture paper?', 'No. Lonar is a trading and sourcing company. We find the right grade and agree specification, price and delivery terms with you in writing.'),
    ('Why are there no prices on the site?', 'Paper prices move with the market. Each quotation confirms the current price, quantity and delivery terms.'),
    ('What should I send for a quote?', 'Grade, basis weight (GSM), reel width or sheet size, quantity and delivery location.'),
    ('Do you trade anything else?', 'Yes, as a smaller activity: maize and selected grains for commercial buyers.'),
]

def run():
    chapters = ''
    for i, (cid, world, word, head, copy, obj, anchor) in enumerate(CHAPTERS):
        flip = ' ch--flip' if i % 2 else ''
        chapters += f'''
<section class="ch{flip}" id="{cid}" data-world="{world}" aria-labelledby="{cid}-t">
  <div class="wrap ch-in">
    <div class="ch-word" aria-hidden="true">{word}</div>
    <div class="ch-copy">
      <p class="ch-k">Paper grade</p>
      <h2 id="{cid}-t">{word}. <span>{head}</span></h2>
      <p>{copy}</p>
      <a class="link" href="contact.html?product={word.replace(' ', '%20') if word != 'White Top' else 'White%20Top%20Testliner'}{'' if word != 'Fluting' else '%20paper'}#quote"><span>Request a Quote</span></a>
      <a class="ch-more" href="products.html#{anchor}">Grade details</a>
    </div>
    <div class="ch-obj"><div class="ch-glow" aria-hidden="true"></div>
      <div class="ch-prop" aria-hidden="true">{obj[2]}</div>
      <div class="ch-main">{obj[1]}</div>
      <ul class="callouts" aria-hidden="true">{''.join(f'<li style="--i:{k}"><i></i><span>{c}</span></li>' for k, c in enumerate(obj[3]))}</ul>
    </div>
  </div>
</section>'''

    faq = ''.join(f'<div><dt>{q}</dt><dd>{a}</dd></div>' for q, a in FAQ)
    gal = ''.join(f'''
      <a class="g-card" href="industries.html#{a}" data-cursor="View">{img(p, alt, sizes='(min-width: 1024px) 30vw, 80vw')}<span class="in"><h3>{t}</h3><p>{d}</p></span></a>''' for (a, t, d, p, alt) in INDUSTRIES)

    pre = '''<script src="assets/js/chapters.js?v=10" defer></script>
<div class="loader" aria-hidden="true"><span class="loader-word">LONAR</span><span class="loader-n">0</span></div>
<div class="worlds" aria-hidden="true"><i data-w="navy"></i><i data-w="kraft"></i><i data-w="stone"></i><i data-w="paper"></i><i data-w="copper"></i><i data-w="ivory"></i></div>
'''
    body = f'''
<!-- HERO: dark stage, giant wordmark behind a scene of reels -->
<section class="stage" data-world="navy" aria-labelledby="hero-title">
  <div class="stage-light" aria-hidden="true"></div>
  <div class="stage-word" aria-hidden="true">{''.join(f'<span style="--i:{k}">{c}</span>' for k, c in enumerate('LONAR'))}</div>
  <div class="scene" aria-hidden="true">
    <div class="ch-glow"></div>
    <div class="sc-r sc-r--back1" data-depth="0.25">{O2.reel('white','hw',tail=False,seed=21)}</div>
    <div class="sc-r sc-r--back2" data-depth="0.35">{O2.reel('test','ht',tail=False,seed=22)}</div>
    <div class="sc-r sc-r--main" data-depth="0.6">{O2.reel('kraft','hk',label='KRAFTLINER',seed=23)}</div>
    <div class="sc-p sc-p--1" data-depth="1.2">{O2.board_piece('p1',130)}</div>
    <div class="sc-p sc-p--2" data-depth="1.6">{O2.board_piece('p2',90)}</div>
    <div class="sc-p sc-p--3" data-depth="0.9">{O2.board_piece('p3',70)}</div>
    <div class="dust">{''.join(f'<i style="--x:{(k*37)%100}%;--d:{6+(k*7)%9}s;--dl:-{(k*13)%11}s;--s:{2+(k%3)}px"></i>' for k in range(28))}</div>
    <ul class="tags"><li class="t1"><i></i>Kraftliner</li><li class="t2"><i></i>White Top</li><li class="t3"><i></i>Testliner</li></ul>
  </div>
  <div class="wrap stage-in">
    <div class="stage-copy">
      <h1 id="hero-title" data-split>Paper and board.<br><em>Sourced for Nigeria.</em></h1>
      <p class="stage-lead">Kraftliner, testliner, fluting and packaging board for converters, printers and carton makers.</p>
      <div class="btn-row"><a class="btn btn--gold" href="contact.html#quote" data-magnetic=".25">Request a Quote {ARROW}</a><a class="btn btn--ghost-light" href="products.html">View products</a></div>
    </div>
    <div class="stage-side">
      <p class="stage-k">Paper grades</p>
      <ul class="stage-grades" role="list">{''.join(f'<li><a href="#{c[0]}"><b>0{k+1}</b>{c[2]}</a></li>' for k, c in enumerate(CHAPTERS))}</ul>
    </div>
  </div>
  <div class="stage-ticker" aria-hidden="true"><div>{'<span>Kraftliner</span><span>Testliner</span><span>White Top Testliner</span><span>Fluting</span><span>Packaging board</span><span>Paperboard</span>' * 4}</div></div>
</section>

<!-- STATEMENT -->
<section class="say" data-world="navy" aria-label="Who we are">
  <div class="wrap"><p class="statement say-text" data-scrub>Lonar is a Nigerian trading and sourcing company. Our focus is paper and paper-related raw materials: the liners, fluting and board that the country&rsquo;s converters, printers and carton makers turn into packaging.</p></div>
</section>

<!-- GRADE CHAPTERS: one idea each, colour world per grade -->
{chapters}

<!-- SPEC CHAPTER (light) -->
<section class="spec" id="anatomy" data-world="ivory" aria-labelledby="anat-title">
  <div class="wrap anatomy">
    <div>
      <h2 id="anat-title">Three layers.<br><em>One box.</em></h2>
      <p class="lead mt-s">Corrugated board is two liners with fluting between them. Switch the board type or take it apart.</p>
      <div class="board-ctrl" role="group" aria-label="Board view">
        <div class="seg"><button type="button" data-wall="single" aria-pressed="true">Single wall</button><button type="button" data-wall="double" aria-pressed="false">Double wall</button></div>
        <button type="button" class="tog" data-explode aria-pressed="true"><span class="tog-k" aria-hidden="true"></span>Exploded view</button>
      </div>
      <div class="layer-btns" role="group" aria-label="Board layers">
        <button class="layer-btn" type="button" data-target="top" aria-pressed="false"><span class="sw" aria-hidden="true"></span><strong>Outer liner</strong><span>Kraftliner, or White Top Testliner for print.</span></button>
        <button class="layer-btn" type="button" data-target="flute" aria-pressed="false"><span class="sw" aria-hidden="true"></span><strong>Fluting</strong><span>The corrugating medium.</span></button>
        <button class="layer-btn dw-only" type="button" data-target="middle" aria-pressed="false"><span class="sw" aria-hidden="true"></span><strong>Middle liner</strong><span>Double wall only.</span></button>
        <button class="layer-btn" type="button" data-target="bottom" aria-pressed="false"><span class="sw" aria-hidden="true"></span><strong>Inner liner</strong><span>Testliner or kraftliner.</span></button>
      </div>
    </div>
    <figure class="board-fig" data-reveal="fade">{visuals.board3d()}<figcaption class="board-cap">Illustration, not to scale.</figcaption></figure>
  </div>
</section>

<!-- SUPPLY CHAIN: horizontal line, no pinning -->
<section class="flow" id="chain" data-world="navy" aria-labelledby="chain-title">
  <div class="wrap">
    <h2 id="chain-title">Between the mill<br><em>and the production line.</em></h2>
    <ol class="flow-row" data-reveal="fade">
      <li><b>Mills</b><span>Make liner, fluting and board.</span></li>
      <li class="is-lonar"><b>Lonar</b><span>Sources the grade, agrees terms in writing, coordinates supply.</span></li>
      <li><b>Converters</b><span>Turn reels into board and sheets.</span></li>
      <li><b>Carton makers</b><span>Print, cut and glue the box.</span></li>
      <li><b>Brands</b><span>Pack and ship their goods.</span></li>
    </ol>
  </div>
</section>

<!-- INDUSTRIES SHELF -->
<section class="shelf" id="industries" data-world="navy" aria-labelledby="ind-title">
  <div class="wrap gallery-head">
    <h2 id="ind-title">Built for the industries<br><em>that make the box.</em></h2>
    <div class="gal-ctrl"><button class="prev" type="button" aria-label="Previous industries" aria-controls="ind-gallery">{ARROW}</button><button class="next" type="button" aria-label="Next industries" aria-controls="ind-gallery">{ARROW}</button></div>
  </div>
  <div class="gallery" id="ind-gallery" tabindex="0" aria-label="Industries, scroll sideways">{gal}
  </div>
</section>

<!-- STRAIGHT ANSWERS -->
<section class="answers" id="answers" data-world="navy" aria-labelledby="faq-title">
  <div class="wrap answers-in">
    <h2 id="faq-title">Straight<br>answers.</h2>
    <dl class="faq">{faq}</dl>
  </div>
</section>

<!-- AGRICULTURE (small) -->
<section class="agri-mini" id="agri" data-world="navy" aria-labelledby="agri-title">
  <div class="wrap agri-mini-in">
    <figure>{img('maize-kernels', 'Close-up of dried yellow maize kernels', sizes='(min-width: 900px) 30vw, 90vw', default=640)}</figure>
    <div><h2 id="agri-title">Also: maize and grains.</h2><p>A smaller activity alongside paper: maize and selected grains for commercial buyers.</p><a class="link" href="agriculture.html"><span>Agricultural commodities</span></a></div>
  </div>
</section>

<!-- CLOSE: the moment -->
<section class="close" id="enquire" data-world="navy" aria-labelledby="close-title">
  <div class="stage-word close-word" aria-hidden="true">LONAR</div>
  <div class="wrap close-in">
    <h2 id="close-title" data-split>Tell us the grade.<br><em>We&rsquo;ll source the supply.</em></h2>
    <ol class="close-steps"><li>Send your requirement</li><li>We source and match</li><li>Written quotation</li><li>We coordinate the order</li></ol>
    <div class="close-act"><a class="btn-orb" href="contact.html#quote" data-magnetic=".35">Request<br>a Quote{ARROW}</a><span class="alt">Or email <a href="mailto:{EMAIL}">{EMAIL}</a></span></div>
  </div>
</section>
'''
    page('index.html',
         'Lonar Trading Company | Paper & Packaging Raw Materials, Nigeria',
         'Nigerian trading and sourcing company supplying kraftliner, testliner, white top testliner, fluting paper and packaging board to converters, printers and carton manufacturers.',
         body, light=False, pre=pre)

if __name__ == '__main__':
    run()
