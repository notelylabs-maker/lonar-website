from common import *
from urllib.parse import quote
from home import anatomy_section
import visuals

SPEC_NOTE = 'Confirmed in each quotation. Basis weight (GSM), reel width, reel diameter and core size are agreed to your requirement.'

PAPER = [
    dict(id='kraftliner', name='Kraftliner', photo='kraft-rolls-green', alt='Rolls of brown kraft paper',
         desc='A strong liner made mainly from virgin kraft fibre. Kraftliner gives corrugated board its burst strength, stiffness and resistance to moisture, which makes it the preferred outer liner for cartons that carry heavy loads, travel long distances or face humid conditions.',
         forms='Brown kraftliner in reels. White-top kraftliner on request.',
         apps=['Heavy-duty and export cartons', 'Food, beverage and fresh-produce packaging', 'Outer liners for single-, double- and triple-wall board']),
    dict(id='testliner', name='Testliner', photo='kraft-roll-unwound', alt='An unwound roll of brown liner paper',
         desc='A liner made predominantly from recycled fibre. Testliner offers dependable performance at an economical cost and is the everyday choice for general-purpose corrugated cartons and inner liners.',
         forms='Brown testliner in reels.',
         apps=['General-purpose shipping cartons', 'Inner liners of corrugated board', 'Domestic distribution and secondary packaging']),
    dict(id='white-top', name='White Top Testliner', photo='paper-reel-white', alt='A large reel of white-top paper',
         desc='A recycled-fibre liner finished with a bright white top layer. It gives a clean, printable face for branded cartons while keeping the economy of a testliner.',
         forms='White top testliner in reels.',
         apps=['Printed retail and consumer-goods cartons', 'Shelf-ready and display packaging', 'Boxes where appearance matters']),
    dict(id='fluting', name='Fluting paper', photo='corrugated-roll', alt='A rolled length of corrugated fluting',
         desc='The corrugating medium: the wave-shaped middle layer formed on the corrugator and bonded between two liners. Fluting gives corrugated board its thickness, cushioning and crush resistance.',
         forms='Recycled fluting (medium) in reels. Semi-chemical fluting on request.',
         apps=['Single-, double- and triple-wall corrugated board', 'All common flute profiles, such as B, C and E', 'Protective and cushioning packaging']),
]

BOARD = [
    dict(id='packaging-board', name='Packaging board', photo='board-sheets-stack', alt='A neat stack of packaging board sheets',
         desc='Folding boxboard and coated board grades with a smooth, printable surface, for folding cartons.',
         apps='Folding cartons for food, personal care and consumer goods; printed packaging.'),
    dict(id='paperboard', name='Paperboard', photo='board-pile-edges', alt='Edges of stacked paperboard sheets',
         desc='Solid and grey board grades used where rigidity and thickness matter more than print.',
         apps='Rigid boxes, tubes and cores, partitions, book covers and backing boards.'),
    dict(id='carton-materials', name='Carton-making materials', photo='forklift-board-warehouse', alt='Stacks of board in a warehouse with a forklift',
         desc='Liner, fluting and board matched to the board construction and carton style you produce.',
         apps='Carton plants and box makers producing printed or plain cartons.'),
    dict(id='corrugated-materials', name='Corrugated packaging materials', photo='corrugated-board-edges', alt='Close-up of corrugated board edges',
         desc='Paper in reels for corrugators producing single-, double- and triple-wall board, supplied as matched liner and fluting.',
         apps='Corrugators and corrugated packaging manufacturers.'),
]

def enquire(name, label='Enquire about this product'):
    return f'<a class="btn" href="contact.html?product={quote(name)}#quote">{label} {ARROW}</a>'

def run():
    paper_html = ''
    for i, p in enumerate(PAPER):
        apps = ''.join(f'<li>{a}</li>' for a in p['apps'])
        paper_html += f'''
    <article class="product" id="{p['id']}" aria-labelledby="{p['id']}-t">
      <figure class="product-media" data-reveal="img">{img(p['photo'], p['alt'], sizes='(min-width: 900px) 50vw, 100vw')}<figcaption>Illustrative photograph</figcaption></figure>
      <div class="product-body" data-reveal>
        <span class="n">Paper grade</span>
        <h3 id="{p['id']}-t">{p['name']}</h3>
        <p>{p['desc']}</p>
        <dl class="kv" data-stagger="70">
          <div><dt>Supplied as</dt><dd>{p['forms']}</dd></div>
          <div><dt>Applications</dt><dd><ul>{apps}</ul></dd></div>
          <div><dt>Specifications</dt><dd>{SPEC_NOTE}</dd></div>
        </dl>
        {visuals.flute_profiles() if p['id'] == 'fluting' else ''}
        <div class="btn-row">{enquire(p['name'])}</div>
      </div>
    </article>'''

    board_html = ''.join(f'''
      <article class="mini" id="{b['id']}" data-reveal style="--d:{(i%2)*100}">
        <div class="media">{img(b['photo'], b['alt'], sizes='(min-width: 700px) 50vw, 100vw')}</div>
        <div class="body">
          <h3>{b['name']}</h3>
          <p>{b['desc']}</p>
          <p class="apps"><strong>Applications</strong>{b['apps']}</p>
          <p class="small muted">Specifications confirmed in each quotation.</p>
          <div><a class="link" href="contact.html?product={quote(b['name'])}#quote"><span>Enquire</span><span class="sr-only"> about {b['name']}</span>{ARROW}</a></div>
        </div>
      </article>''' for i, b in enumerate(BOARD))

    body = f'''
{page_hero('Products', 'Paper grades, packaging board<br>and <em>carton-making materials.</em>',
  'Our catalogue centres on the papers and boards that Nigeria&rsquo;s corrugators, converters, printers and carton makers depend on. We do not publish prices or stock levels: every grade is quoted to your specification.',
  img('paper-reels-warehouse', 'Warehouse aisle lined with large paper reels', sizes='100vw', eager=True, default=1280))}

<nav class="subnav" aria-label="Product categories">
  <div class="wrap"><ul>
    <li><a href="#paper-grades">Paper grades<small>04</small></a></li>
    <li><a href="#board">Packaging board &amp; materials<small>04</small></a></li>
    <li><a href="#guide">Buyer&rsquo;s guide</a></li>
    <li><a href="#other">Other grades</a></li>
    <li><a href="#agri">Agricultural commodities<small>02</small></a></li>
    <li><a href="#enquiry">How to enquire</a></li>
  </ul></div>
</nav>

<section class="section" id="paper-grades" aria-labelledby="paper-title">
  <div class="wrap">
    <div class="cat-head">
      <span class="cat-big" aria-hidden="true">01</span>
      <p class="label" data-reveal>Category 01 · Primary</p>
      <h2 id="paper-title" data-reveal>Paper grades</h2>
      <p class="lead" data-reveal>Liners and fluting supplied in reels for corrugated board production. Together they make up the board in almost every shipping carton.</p>
    </div>
    {paper_html}
  </div>
</section>

<section class="section stone" id="board" aria-labelledby="board-title">
  <div class="wrap">
    <div class="cat-head">
      <span class="cat-big" aria-hidden="true">02</span>
      <p class="label" data-reveal>Category 02 · Primary</p>
      <h2 id="board-title" data-reveal>Packaging board &amp; materials</h2>
      <p class="lead" data-reveal>Board grades and materials for folding cartons, rigid packaging and corrugated box manufacture.</p>
    </div>
    <div class="mini-grid">{board_html}
    </div>
  </div>
</section>

<section class="section white" id="guide" aria-labelledby="guide-title">
  <div class="wrap">
    <div class="section-head section-head--split">
      <div><h2 id="guide-title">Kraftliner or testliner?</h2></div>
      <p class="lead">A quick guide to the two most common liners. The right choice depends on what the box carries, how far it travels and how it is stored. We are happy to talk it through before you order.</p>
    </div>
    <table class="compare">
      <thead><tr><td></td><th scope="col">Kraftliner</th><th scope="col">Testliner</th></tr></thead>
      <tbody>
        <tr><th scope="row">Fibre</th><td data-h="Kraftliner">Mainly virgin kraft fibre</td><td data-h="Testliner">Mainly recycled fibre</td></tr>
        <tr><th scope="row">Strength</th><td data-h="Kraftliner">Higher burst strength and stiffness</td><td data-h="Testliner">Reliable for general-purpose boxes</td></tr>
        <tr><th scope="row">Moisture</th><td data-h="Kraftliner">Better resistance in humid conditions</td><td data-h="Testliner">Best kept in dry storage and transport</td></tr>
        <tr><th scope="row">Typical use</th><td data-h="Kraftliner">Heavy, export and fresh-produce cartons</td><td data-h="Testliner">Domestic shipping and inner liners</td></tr>
        <tr><th scope="row">Cost</th><td data-h="Kraftliner">Higher</td><td data-h="Testliner">More economical</td></tr>
        <tr><th scope="row">White top option</th><td data-h="Kraftliner">White-top kraftliner, on request</td><td data-h="Testliner">White Top Testliner, for printed boxes</td></tr>
      </tbody>
      <caption>General characteristics of each grade family. Exact performance depends on the specific grade and basis weight, confirmed in each quotation.</caption>
    </table>
    <div class="btn-row mt-m"><a class="btn" href="contact.html#quote">Ask which grade suits your boxes</a></div>
  </div>
</section>

<section class="section--tight" id="other" aria-labelledby="other-title">
  <div class="wrap two-col" style="align-items:center">
    <div data-reveal>
      <p class="label">Other paper &amp; board grades</p>
      <h2 id="other-title" class="mt-s h3" style="font-size:clamp(1.3rem,1.1rem + .8vw,1.75rem);font-weight:500">Need a grade that is not listed?</h2>
    </div>
    <div data-reveal style="--d:100">
      <p class="muted">We also source other relevant paper and board grades for converters, printers and packaging producers on request. Tell us the grade, basis weight and quantity, and we will confirm in writing whether and on what terms we can supply it.</p>
      <div class="btn-row mt-s">{enquire('Other paper grade', 'Ask about another grade')}</div>
    </div>
  </div>
</section>

<section class="section white" id="agri" aria-labelledby="agri-title">
  <div class="wrap">
    <div class="cat-head">
      <p class="label" data-reveal>Category 03 · Secondary</p>
      <h2 id="agri-title" data-reveal class="h3" style="font-size:clamp(1.4rem,1.2rem + .8vw,1.9rem);font-weight:500">Agricultural commodities</h2>
      <p class="muted" data-reveal>A smaller, complementary activity alongside our paper business.</p>
    </div>
    <div class="mini-grid">
      <article class="mini" data-reveal>
        <div class="media">{img('maize-sacks', 'Maize kernels in open jute sacks', sizes='(min-width: 700px) 50vw, 100vw', default=1080)}</div>
        <div class="body">
          <h3>Maize</h3>
          <p>Sourced and traded for commercial buyers such as feed mills and food processors.</p>
          <p class="small muted">Grade, quality parameters, quantity and terms confirmed in each quotation.</p>
          <div><a class="link" href="contact.html?product=Maize#quote"><span>Enquire about maize</span>{ARROW}</a></div>
        </div>
      </article>
      <article class="mini" data-reveal style="--d:100">
        <div class="media">{img('silos-twilight', 'Grain silos at twilight', sizes='(min-width: 700px) 50vw, 100vw', default=1080)}</div>
        <div class="body">
          <h3>Selected grains</h3>
          <p>Other grains sourced on request for commercial buyers, subject to confirmation of availability.</p>
          <p class="small muted">Tell us the commodity, quantity and delivery location.</p>
          <div><a class="link" href="contact.html?product={quote('Selected grains')}#quote"><span>Enquire about grains</span>{ARROW}</a></div>
        </div>
      </article>
    </div>
    <p class="mt-m" data-reveal><a class="link" href="agriculture.html"><span>More about agricultural commodities</span>{ARROW}</a></p>
  </div>
</section>

{anatomy_section()}

<section class="section" id="enquiry" aria-labelledby="enq-title">
  <div class="wrap two-col">
    <div data-reveal>
      <p class="label">How to enquire</p>
      <h2 id="enq-title" class="mt-s">What to include in your request.</h2>
      <p class="lead mt-s">The more precisely you describe the material, the faster we can come back with an accurate quotation.</p>
      <figure class="reel-fig" data-reveal="fade">{visuals.reel_spec()}</figure>
    </div>
    <div data-reveal style="--d:100">
      <dl class="kv" data-stagger="70">
        <div><dt>Grade</dt><dd>e.g. kraftliner, testliner, white top testliner, fluting, board grade</dd></div>
        <div data-dim="gsm"><dt>Basis weight</dt><dd>GSM (grams per square metre)</dd></div>
        <div data-dim="width"><dt>Size</dt><dd>Reel width, reel diameter and core size, or sheet dimensions</dd></div>
        <div><dt>Quantity</dt><dd>Tonnes or number of reels; one-off or recurring</dd></div>
        <div><dt>Delivery</dt><dd>Delivery location in Nigeria and required timing</dd></div>
      </dl>
      <div class="note mt-m"><span><strong>No published prices.</strong> Prices, availability and delivery terms change with the market, so they are confirmed in writing in each quotation.</span></div>
    </div>
  </div>
</section>

{cta()}
'''
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": "Lonar product catalogue",
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "url": BASE + 'products.html#' + a}
                              for i, (n, a) in enumerate([(p['name'], p['id']) for p in PAPER] + [(b['name'], b['id']) for b in BOARD] + [('Maize', 'agri'), ('Selected grains', 'agri')])]}
    page('products.html', 'Products: Kraftliner, Testliner, Fluting & Packaging Board | Lonar',
         'Kraftliner, testliner, white top testliner, fluting paper, packaging board, paperboard and carton-making materials, sourced to specification for Nigerian converters and carton makers.',
         body, ld=ld)

if __name__ == '__main__':
    run()
