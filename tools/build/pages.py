from common import *
from urllib.parse import quote

def about():
    body = f'''
{page_hero('About', 'A trading company built<br>around <em>paper.</em>',
  'Lonar Trading Company Limited is a Nigerian company that trades and sources paper and paper-related raw materials for the paper converting, printing, packaging and carton manufacturing industries, with a secondary activity in selected agricultural commodities.',
  img('warehouse-aisle', 'A long warehouse aisle lined with stocked racking', sizes='100vw', eager=True, default=1600))}

<section class="section" aria-labelledby="who-title">
  <div class="wrap intro">
    <div><p class="label" data-reveal>Who we are</p></div>
    <div>
      <h2 id="who-title" class="statement" data-reveal style="font-weight:400">We connect the businesses that make paper with the businesses that <strong>turn it into packaging.</strong></h2>
      <div class="two-col mt-l" data-reveal style="--d:100">
        <div class="prose muted">
          <p>Lonar is a trading and sourcing company. We do not manufacture paper; we source it. Our role is to understand what a converter, printer or carton maker needs, find the right grade, and agree a clear specification, price and set of delivery terms for it.</p>
        </div>
        <div class="prose muted">
          <p>Paper and paper-related raw materials are our main business: kraftliner, testliner, white top testliner, fluting paper, packaging board and the materials used to make cartons and corrugated boxes. Alongside this, we source maize and selected grains for commercial buyers.</p>
        </div>
      </div>
      <dl class="facts" data-reveal style="--d:160">
        <div><dt>Registered name</dt><dd>Lonar Trading Company Limited</dd></div>
        <div><dt>Registration</dt><dd>{RC}, Nigeria</dd></div>
        <div><dt>Head office</dt><dd>Central Business District, Abuja</dd></div>
      </dl>
    </div>
  </div>
</section>

<section class="stone" aria-labelledby="approach-title">
  <div class="split-media">
    <figure class="media" data-reveal="img" data-parallax="40">{img('container-port', 'Shipping containers stacked at a cargo port', sizes='(min-width: 900px) 50vw, 100vw')}</figure>
    <div class="copy">
      <p class="label" data-reveal>Our approach</p>
      <h2 id="approach-title" data-reveal>Focused sourcing, <em>clearly agreed.</em></h2>
      <p class="muted" data-reveal>We have chosen not to be a general trader. Concentrating on paper and packaging materials lets us understand the grades, the terminology and the way our customers&rsquo; production lines use them.</p>
      <ul class="chips" data-stagger="70">
        <li><span>Specification-led sourcing</span></li><li><span>Written quotations</span></li><li><span>One-off or recurring supply</span></li><li><span>Long-term relationships</span></li>
      </ul>
      <p data-reveal><a class="link" href="services.html"><span>How we work with customers</span>{ARROW}</a></p>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="serve-title">
  <div class="wrap">
    <div class="section-head section-head--split">
      <div><p class="label" data-reveal>Who we serve</p><h2 id="serve-title" class="mt-s" data-reveal>The paper and packaging value chain.</h2></div>
      <p class="lead" data-reveal style="--d:100">Our customers are the businesses that turn paper and board into finished products.</p>
    </div>
    <ul class="chips" data-stagger="70">
      <li><a href="industries.html#converting">Paper converters</a></li>
      <li><a href="industries.html#cartons">Carton manufacturers</a></li>
      <li><a href="industries.html#corrugated">Corrugated box makers</a></li>
      <li><a href="industries.html#printing">Printers</a></li>
      <li><a href="industries.html#packaging">Packaging producers</a></li>
      <li><a href="agriculture.html">Commercial buyers of maize and grains</a></li>
    </ul>
  </div>
</section>

<section class="section dark" aria-labelledby="phil-title">
  <div class="wrap">
    <div class="section-head">
      <p class="label" data-reveal>Commercial philosophy</p>
      <h2 id="phil-title" data-reveal>How we intend to do business.</h2>
    </div>
    <div class="principles">
      <div data-reveal><h3>Say what we can supply</h3><p>We confirm grades, quantities and terms in writing, and we tell you plainly when a requirement is outside what we can source.</p></div>
      <div data-reveal style="--d:80"><h3>Work to your specification</h3><p>Your production line runs on a particular grade and size. That is the starting point of every quotation.</p></div>
      <div data-reveal style="--d:160"><h3>Build for the long term</h3><p>We would rather earn a repeat customer than win a single order. Reliable, professional relationships come first.</p></div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="values-title">
  <div class="wrap">
    <div class="section-head">
      <p class="label" data-reveal>Our core values</p>
      <h2 id="values-title" data-reveal>What we stand for.</h2>
    </div>
    <ol class="values" data-stagger="90">
      <li><h3>Integrity</h3><p>We conduct our business with honesty, transparency and ethical practices.</p></li>
      <li><h3>Reliability</h3><p>We deliver on our promises and maintain consistent performance.</p></li>
      <li><h3>Quality</h3><p>We prioritise sourcing and delivering high-quality products and services.</p></li>
      <li><h3>Efficiency</h3><p>We streamline our processes to ensure timely, cost-effective solutions.</p></li>
      <li><h3>Partnership</h3><p>We build strong, mutually beneficial relationships with our clients and suppliers.</p></li>
    </ol>
  </div>
</section>

{cta('Working with paper or packaging? <em>Let&rsquo;s talk.</em>')}
'''
    page('about.html', 'About Lonar Trading Company Limited | Paper Trading & Sourcing, Nigeria',
         'Lonar Trading Company Limited (RC 8080526) is a Nigerian trading and sourcing company focused on paper and paper-related raw materials, with a secondary activity in agricultural commodities.', body)


INDUSTRIES = [
    ('corrugated', 'Corrugated packaging', 'corrugated-board-edges', 'Close-up of corrugated board showing liner and fluting layers',
     'Corrugators bond fluting between two liners to make single-, double- and triple-wall board. The choice of liner and fluting grade decides the strength, stacking performance and print quality of the finished box.',
     'We source liner and fluting reels as matched materials, so the board you produce performs the way your customers expect.',
     [('Kraftliner', 'kraftliner'), ('Testliner', 'testliner'), ('White Top Testliner', 'white-top'), ('Fluting paper', 'fluting')]),
    ('cartons', 'Carton manufacturing', 'packaging-worker-board', 'Worker checking board in a packaging plant',
     'Carton makers print, cut, crease and glue board into folding cartons and corrugated boxes. They need board with the right surface for print and the right stiffness for the pack.',
     'We supply packaging board and carton-making materials to the specification your cartons require.',
     [('Packaging board', 'packaging-board'), ('Carton-making materials', 'carton-materials'), ('White Top Testliner', 'white-top')]),
    ('converting', 'Paper converting', 'paper-reel-machine', 'A large paper reel mounted on a converting machine',
     'Converters slit, rewind, sheet and laminate parent reels into products such as sheets, tubes, cores and laminated board. A steady supply of reels in the correct grade and width keeps their lines running.',
     'We source reels in the grades and dimensions your converting equipment is set up for.',
     [('Kraftliner', 'kraftliner'), ('Testliner', 'testliner'), ('Paperboard', 'paperboard')]),
    ('printing', 'Printing', 'printing-press-sheets', 'Printed sheets on a printing press',
     'Packaging printers need a consistent, bright surface that takes ink well and runs reliably through the press.',
     'White top testliner and coated packaging board give a clean printable face for branded packaging.',
     [('White Top Testliner', 'white-top'), ('Packaging board', 'packaging-board')]),
    ('packaging', 'Packaging production', 'paper-tubes-stack', 'Stacked paper tubes and cores',
     'Producers of rigid boxes, tubes, cores, partitions and protective packaging rely on board with the right thickness and rigidity.',
     'We source paperboard and related grades for structural and protective packaging.',
     [('Paperboard', 'paperboard'), ('Corrugated materials', 'corrugated-materials'), ('Fluting paper', 'fluting')]),
]

def industries():
    blocks = ''
    for n_, (id_, name, photo, alt, p1, p2, mats) in enumerate(INDUSTRIES):
        chips = ''.join(f'<li><a href="products.html#{a}">{n}</a></li>' for n, a in mats)
        blocks += f'''
    <article class="ind" id="{id_}" aria-labelledby="{id_}-t">
      <figure class="media" data-reveal="img">{img(photo, alt, sizes='(min-width: 900px) 55vw, 100vw')}</figure>
      <div class="copy" data-reveal>
        <h2 id="{id_}-t">{name}</h2>
        <p>{p1}</p>
        <p>{p2}</p>
        <p class="label label--plain" style="margin-top:6px">Relevant materials</p>
        <ul class="chips">{chips}</ul>
        <div><a class="link" href="contact.html#quote"><span>Request a Quote</span>{ARROW}</a></div>
      </div>
    </article>'''
    body = f'''
{page_hero('Industries', 'The industries that turn<br>paper into <em>packaging.</em>',
  'Our customers work in paper converting, carton manufacturing, corrugated packaging, printing and packaging production. Here is how the materials we source support each one.',
  img('printing-press-sheets', 'Printed sheets on a printing press', sizes='100vw', eager=True, default=1600))}
<section class="section" aria-label="Industries">
  <div class="wrap">{blocks}
  </div>
</section>
{cta()}
'''
    page('industries.html', 'Industries We Serve: Corrugated, Cartons, Converting & Printing | Lonar',
         'Paper and board for corrugated packaging, carton manufacturing, paper converting, printing and packaging production in Nigeria.', body)


SERVICES = [
    ('Paper &amp; board sourcing', 'We find liner, fluting and board grades to match your requirement, from local and international supply sources.',
     ['Kraftliner, testliner and white top testliner', 'Fluting paper and corrugating medium', 'Packaging board and paperboard']),
    ('Product selection', 'Not sure which grade suits the job? We help you compare options against your application, machine set-up and budget before you buy.',
     ['Liner and fluting combinations', 'Basis weight (GSM) and reel size', 'Print surface requirements']),
    ('Material trading', 'We buy and sell paper and packaging materials on clearly agreed commercial terms, for one-off or recurring requirements.',
     ['Written quotations', 'Agreed price, quantity and timing', 'Flexible order sizes']),
    ('Supplier &amp; buyer coordination', 'We manage communication between supplier and buyer, so specifications, documents and timings stay aligned through to delivery on the agreed terms.',
     ['Single point of contact', 'Order follow-up', 'Clear updates']),
    ('Agricultural commodity sourcing', 'As a secondary activity, we source maize and selected grains for commercial buyers.',
     ['Maize', 'Selected grains on request']),
]

def services():
    items = ''.join(f'''
    <article class="svc" data-reveal>
      <h3>{t}</h3>
      <div><p>{d}</p><ul>{''.join(f'<li>{x}</li>' for x in li)}</ul></div>
    </article>''' for i, (t, d, li) in enumerate(SERVICES))
    body = f'''
{page_hero('Services', 'Trading and sourcing,<br><em>done properly.</em>',
  'What we do for paper and packaging businesses: from identifying the right grade to agreeing terms and coordinating the order.',
  img('container-port', 'Shipping containers stacked at a cargo port', sizes='100vw', eager=True, default=1600))}
<section class="section" aria-label="Services">
  <div class="wrap">{items}
  </div>
</section>
<section class="section white" aria-labelledby="how-title">
  <div class="wrap">
    <div class="section-head section-head--split">
      <div><p class="label" data-reveal>Process</p><h2 id="how-title" class="mt-s" data-split>How an order<br><em>comes together.</em></h2></div>
      <p class="lead" data-reveal>Four steps, each confirmed in writing, so you always know where your order stands.</p>
    </div>
    <ol class="process">
      <li data-reveal><span class="tick" aria-hidden="true"></span><h3>Requirement</h3><p>You send the grade, GSM, size, quantity and delivery location.</p></li>
      <li data-reveal style="--d:120"><span class="tick" aria-hidden="true"></span><h3>Sourcing</h3><p>We identify suitable material and check it against your specification.</p></li>
      <li data-reveal style="--d:240"><span class="tick" aria-hidden="true"></span><h3>Quotation</h3><p>Specification, price, delivery terms and timing are confirmed in writing.</p></li>
      <li data-reveal style="--d:360"><span class="tick" aria-hidden="true"></span><h3>Coordination</h3><p>On your confirmation we coordinate the order through to delivery on the agreed terms.</p></li>
    </ol>
  </div>
</section>
{cta()}
'''
    page('services.html', 'Services: Paper & Board Sourcing and Trading | Lonar Trading Company',
         'Paper and board sourcing, product selection, material trading, supplier and buyer coordination, and agricultural commodity sourcing for Nigerian businesses.', body)


def agriculture():
    body = f'''
{page_hero('Agricultural commodities', 'Agricultural <em>commodities.</em>',
  'Alongside our main paper business, Lonar sources and trades selected agricultural commodities for commercial buyers.',
  img('maize-kernels', 'Close-up of dried yellow maize kernels', sizes='100vw', eager=True, default=1600))}
<section class="section" aria-labelledby="agri-what">
  <div class="wrap">
    <div class="agri-band" style="grid-template-columns:1fr;border:0">
      <div class="two-col" style="align-items:center">
        <div class="agri2-media"><figure class="a" data-reveal="img">{img('maize-sacks', 'Maize kernels in open jute sacks', sizes='(min-width: 900px) 30vw, 70vw', default=640)}</figure><figure class="b" data-reveal="img" style="--d:200">{img('silos-twilight', 'Grain silos at twilight', sizes='(min-width: 900px) 20vw, 46vw', default=640)}</figure></div>
        <div class="copy">
          <p class="label">A secondary activity</p>
          <h2 id="agri-what">Maize and selected grains</h2>
          <p>Our agricultural trading is a complementary activity to our paper business, not an equal division. We source maize and selected grains where we can meet a buyer&rsquo;s requirement on clear, agreed terms.</p>
          <p>Commodities, quality parameters, quantities and delivery terms are confirmed in each quotation.</p>
        </div>
      </div>
    </div>
    <div class="mini-grid mt-l">
      <article class="mini" data-reveal>
        <div class="body">
          <h3>Maize</h3>
          <p>For commercial buyers such as feed mills, food processors and other industrial users.</p>
          <div><a class="btn btn--sm" href="contact.html?product=Maize#quote">Enquire about maize {ARROW}</a></div>
        </div>
      </article>
      <article class="mini" data-reveal style="--d:100">
        <div class="body">
          <h3>Selected grains</h3>
          <p>Other grains on request, subject to confirmation of availability.</p>
          <div><a class="btn btn--sm btn--ghost" href="contact.html?product={quote('Selected grains')}#quote">Enquire about grains {ARROW}</a></div>
        </div>
      </article>
    </div>
    <div class="note mt-l" data-reveal><span><strong>Looking for paper or packaging materials?</strong> They are our main business. <a href="products.html">See the product catalogue</a>.</span></div>
  </div>
</section>
{cta('Tell us the commodity. <em>We&rsquo;ll confirm what we can supply.</em>', 'Share the commodity, quantity and delivery location, and we&rsquo;ll respond with a written quotation.')}
'''
    page('agriculture.html', 'Agricultural Commodities: Maize & Selected Grains | Lonar Trading Company',
         'Lonar Trading Company Limited sources and trades maize and selected grains for commercial buyers in Nigeria, alongside its main paper business.', body)


def contact():
    grid_bg = '<svg class="grid-bg" aria-hidden="true" focusable="false"><defs><pattern id="g" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0v28" fill="none" stroke="currentColor" stroke-width=".6"/></pattern></defs><rect width="100%" height="100%" fill="url(#g)"/></svg>'
    cats = ['Paper grades', 'Packaging board and materials', 'Agricultural commodities', 'Other / not sure']
    body = f'''
{page_hero('Contact', 'Request a Quote.',
  'Tell us the material, specification and quantity you need. We reply by email with a written quotation as soon as possible.', short=True)}

<section class="section" aria-label="Contact details and quote form">
  <div class="wrap contact-grid">
    <aside aria-labelledby="details-title">
      <h2 id="details-title" class="h3" style="font-size:1.2rem;margin-bottom:18px">Company details</h2>
      <ul class="contact-list" data-stagger="80">
        <li><span class="k">Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><span class="k">Office</span><address style="font-style:normal">{'<br>'.join(ADDR_LINES)}</address></li>
        <li><span class="k">Registered company</span><span>Lonar Trading Company Limited · {RC}</span></li>
        <!-- [CHECK] New Lonar phone: add <li><span class="k">Telephone</span><a href="tel:+234...">+234 ...</a></li> once the number is active -->
        <!-- [CHECK] Opening hours: add <li><span class="k">Hours</span><span>Mon–Fri, ...</span></li> -->
      </ul>
      <ol class="steps-mini" aria-label="What happens next" data-stagger="100"><li>You send your requirement</li><li>We check sourcing options against your specification</li><li>You receive a written quotation by email</li></ol>
      <div class="location">
        {REEL}
        <span class="k">Location</span>
        <strong>Central Business District, Abuja</strong>
        <p>Map pending: it will be added once Lonar&rsquo;s office location has been verified. Please email us to arrange a visit.</p>
        <!-- [CHECK] Map: the previous map pin resolved to a different business (Fraser Suites), so it was removed. Add a map only with Lonar's verified address and coordinates. -->
      </div>
    </aside>

    <div class="form-card" id="quote">
      <p class="label">Request a Quote</p>
      <h2 class="mt-s">Your requirement</h2>
      <p class="muted small mt-s">Fields marked <span aria-hidden="true" style="color:var(--copper-text)">*</span><span class="sr-only">with an asterisk</span> are required.</p>
      <form id="quote-form" novalidate>
        <div class="form-grid">
          <div class="field"><label for="f-name">Full name<span class="req" aria-hidden="true">*</span></label><input id="f-name" name="name" autocomplete="name" required maxlength="120" aria-describedby="e-name"><span class="err" id="e-name" aria-live="polite"></span></div>
          <div class="field"><label for="f-company">Company name<span class="req" aria-hidden="true">*</span></label><input id="f-company" name="company" autocomplete="organization" required maxlength="160" aria-describedby="e-company"><span class="err" id="e-company" aria-live="polite"></span></div>
          <div class="field"><label for="f-email">Email<span class="req" aria-hidden="true">*</span></label><input id="f-email" name="email" type="email" autocomplete="email" inputmode="email" required maxlength="160" aria-describedby="e-email"><span class="err" id="e-email" aria-live="polite"></span></div>
          <div class="field"><label for="f-phone">Telephone<span class="opt">(optional)</span></label><input id="f-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" maxlength="20" aria-describedby="e-phone"><span class="err" id="e-phone" aria-live="polite"></span></div>
          <div class="field"><label for="f-category">Product category<span class="req" aria-hidden="true">*</span></label><select id="f-category" name="category" required aria-describedby="e-category"><option value="">Select a category</option>{''.join(f'<option>{c}</option>' for c in cats)}</select><span class="err" id="e-category" aria-live="polite"></span></div>
          <div class="field"><label for="f-product">Product<span class="req" aria-hidden="true">*</span></label><select id="f-product" name="product" required aria-describedby="e-product"><option value="">Select a category first</option></select><span class="err" id="e-product" aria-live="polite"></span></div>
          <div class="cond" data-cond="paper" hidden>
            <p class="form-group-title">Paper &amp; board specification</p>
            <div class="field"><label for="f-gsm">Basis weight (GSM)<span class="opt">(optional)</span></label><input id="f-gsm" name="gsm" maxlength="40" inputmode="text" placeholder="e.g. 150, or 125-175" aria-describedby="e-gsm"><span class="err" id="e-gsm" aria-live="polite"></span></div>
            <div class="field"><label for="f-size">Reel width or sheet size<span class="opt">(optional)</span></label><input id="f-size" name="size" maxlength="120" placeholder="e.g. 1,600 mm reel, 76 mm core"></div>
          </div>
          <div class="cond" data-cond="agri" hidden>
            <p class="form-group-title">Commodity details</p>
            <div class="field full"><label for="f-quality">Grade or quality requirements<span class="opt">(optional)</span></label><input id="f-quality" name="quality" maxlength="200" placeholder="e.g. yellow maize, moisture and foreign-matter limits"></div>
          </div>
          <div class="field"><label for="f-qty">Quantity required<span class="req" aria-hidden="true">*</span></label><input id="f-qty" name="quantity" required maxlength="120" placeholder="e.g. 50 tonnes per month" aria-describedby="e-quantity"><span class="err" id="e-quantity" aria-live="polite"></span></div>
          <div class="field"><label for="f-loc">Delivery location<span class="req" aria-hidden="true">*</span></label><input id="f-loc" name="location" required maxlength="120" autocomplete="address-level1" placeholder="City or state, e.g. Lagos" aria-describedby="e-location"><span class="err" id="e-location" aria-live="polite"></span></div>
          <div class="field full"><label for="f-msg">Additional message<span class="opt">(optional)</span></label><textarea id="f-msg" name="message" maxlength="3000" placeholder="Delivery location, timing, or anything else we should know"></textarea></div>
          <div class="hp" aria-hidden="true"><label for="f-website">Leave this field empty</label><input id="f-website" name="website" tabindex="-1" autocomplete="off"></div>
          <div class="full"><label class="consent"><input type="checkbox" name="privacy" required aria-describedby="e-privacy"><span>I agree that Lonar may use these details to respond to my enquiry, as described in the <a href="privacy.html">privacy policy</a>.<span class="req" aria-hidden="true" style="color:var(--copper-text)">*</span></span></label><span class="err" id="e-privacy" aria-live="polite" style="font-size:.8rem;color:#A32D1C"></span></div>
        </div>
        <div class="form-foot mt-m">
          <p class="small muted">We use your details only to reply to this enquiry. We never share them for marketing.</p>
          <button class="btn btn--copper" type="submit"><span>Send request</span><span class="spinner" aria-hidden="true"></span><span class="btn-label-arrow" aria-hidden="true">{ARROW}</span></button>
        </div>
      </form>
      <div class="form-status" role="status" aria-live="polite"></div>
    </div>
  </div>
</section>

<section class="section white" id="faq" aria-labelledby="faq-title">
  <div class="wrap">
    <div class="section-head"><h2 id="faq-title">Straight answers.</h2></div>
    <dl class="faq" data-stagger="70">
      <div><dt>Do you manufacture paper?</dt><dd>No. Lonar is a trading and sourcing company. We find the right grade from our supply sources and agree the specification, price and delivery terms with you in writing.</dd></div>
      <div><dt>Why are there no prices on the website?</dt><dd>Paper and board prices move with the market. Each quotation confirms the current price, quantity and delivery terms for your order.</dd></div>
      <div><dt>What should I include in a request?</dt><dd>The grade, basis weight (GSM), reel width or sheet size, quantity and delivery location. If you are not sure of the grade, tell us what the boxes or products are for.</dd></div>
      <div><dt>Can you source a grade that is not listed?</dt><dd>Often, yes. Send the grade and specification and we will confirm in writing whether, and on what terms, we can supply it.</dd></div>
      <div><dt>Do you also trade agricultural commodities?</dt><dd>Yes, as a secondary activity: maize and selected grains for commercial buyers.</dd></div>
      <div><dt>How will you reply?</dt><dd>By email, with a written quotation. If anything in your request needs clarifying, we will ask first.</dd></div>
    </dl>
  </div>
</section>
'''
    ld = {"@context": "https://schema.org", "@type": "ContactPage", "name": "Contact Lonar Trading Company Limited", "url": BASE + "contact.html", "about": {"@id": BASE + "#organization"}}
    page('contact.html', 'Contact & Request a Quote | Lonar Trading Company Limited',
         'Request a quote for kraftliner, testliner, fluting paper, packaging board or agricultural commodities. Email info@ltc-ltd.net or use the enquiry form.', body, ld=ld)

if __name__ == '__main__':
    about(); industries(); services(); agriculture(); contact()
