from common import *
import re

UPDATED = '18 December 2026'
R = lambda t: f'<span class="review">[For review: {t}]</span>'

def legal_page(path, crumb, title, lead, sections, meta_title, meta_desc):
    toc = ''.join(f'<li><a href="#{i}">{h}</a></li>' for i, h, _ in sections)
    art = ''.join(f'<h2 id="{i}">{h}</h2>{b}' for i, h, b in sections)
    body = f'''
{page_hero(crumb, title, lead, short=True)}
<section class="section">
  <div class="wrap legal">
    <nav aria-label="On this page"><p class="label label--plain" style="margin-bottom:14px">On this page</p><ol>{toc}</ol></nav>
    <article>
      <p class="updated">Last updated: {UPDATED}</p>
      <div class="note mt-s"><span>This page was prepared as a draft for Lonar Trading Company Limited and should be reviewed by the company&rsquo;s legal adviser before launch. Items marked {R('&hellip;')} need confirmation.</span></div>
      <div class="mt-m">{art}</div>
    </article>
  </div>
</section>'''
    page(path, meta_title, meta_desc, body)

def privacy():
    s = [
     ('who', 'Who we are', f'<p>This website is operated by Lonar Trading Company Limited, a company registered in Nigeria ({RC}), with its office at Plot 294, Leventis Close, Central Business District, Abuja, FCT (&ldquo;Lonar&rdquo;, &ldquo;we&rdquo;, &ldquo;us&rdquo;). For any privacy question, email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p><p>We aim to handle personal data in line with the Nigeria Data Protection Act 2023 and related regulations.</p>'),
     ('collect', 'What we collect', '<p>We collect only what you choose to send us:</p><ul><li><strong>Quote requests:</strong> your name, company name, email address, telephone number (optional), the product, specification and quantity you are interested in, and any message you write.</li><li><strong>Emails:</strong> the content of any email you send us and your email address.</li></ul><p>The website does not ask you to create an account and does not collect payment details.</p>'),
     ('use', 'How we use it', '<p>We use your details to respond to your enquiry, prepare quotations, and manage any resulting business relationship. Our lawful bases are your consent (which you give when you submit the form) and the steps needed before entering into a contract with you.</p><p>We do not sell your data or use it for unrelated marketing.</p>'),
     ('sharing', 'Who we share it with', f'<p>When our online form delivery service is switched on, form submissions are passed to <strong>Web3Forms</strong>, which forwards them to our inbox. Until then, the form opens your own email program and nothing is sent through the website. Our website is hosted on <strong>GitHub Pages</strong>, which processes basic technical data (such as IP addresses) to serve the site securely.</p><p>We may share enquiry details with suppliers only where needed to prepare your quotation, and only the details they need. {R("confirm the email and hosting providers in use at launch")}</p>'),
     ('cookies', 'Cookies and analytics', f'<p>This website does not use advertising or tracking cookies. If we enable website analytics, we will use a privacy-friendly, cookie-free service that counts visits without identifying you, so no cookie banner is required. {R("name the analytics provider, if one is enabled")}</p><p>Your browser may keep small technical files (such as cached pages) to load the site faster; these do not identify you.</p>'),
     ('keep', 'How long we keep it', f'<p>We keep enquiry records for as long as needed to respond and to manage any business relationship, and then for a reasonable period for legal and accounting purposes. {R("confirm retention period, e.g. 24 months after last contact")}</p>'),
     ('rights', 'Your rights', f'<p>You can ask to access, correct or delete your personal data, to withdraw your consent, or to object to how we use it. Email <a href="mailto:{EMAIL}">{EMAIL}</a> and we will respond within the period required by law. You may also complain to the Nigeria Data Protection Commission.</p>'),
     ('security', 'Security', '<p>The website is served over an encrypted (HTTPS) connection. We take reasonable steps to protect the information you send us, but no method of transmission over the internet is completely secure.</p>'),
     ('changes', 'Changes to this policy', '<p>We may update this policy from time to time. The date at the top shows when it was last changed.</p>'),
    ]
    legal_page('privacy.html', 'Privacy policy', 'Privacy policy', 'How Lonar Trading Company Limited collects and uses information sent through this website.', s,
               'Privacy Policy | Lonar Trading Company Limited', 'How Lonar Trading Company Limited collects, uses and protects personal data sent through its website and quote form.')

def terms():
    s = [
     ('about', 'About these terms', f'<p>These terms apply to your use of this website, operated by Lonar Trading Company Limited ({RC}). By using the website you accept them. If you do not agree, please do not use the site.</p>'),
     ('info', 'Website information', '<p>The information on this website is provided for general guidance about our business and the products we trade. It is not an offer to sell. Product descriptions are general; specifications, prices, availability and delivery terms are confirmed only in a written quotation.</p><p>Photographs are illustrative and may not show the actual goods supplied.</p>'),
     ('quotes', 'Quotations and orders', f'<p>A quote request sent through this website does not create a contract. Any sale is governed by the quotation we issue and the terms of sale agreed with you in writing. {R("attach or reference Lonar&rsquo;s standard terms of sale, if any")}</p>'),
     ('ip', 'Intellectual property', '<p>The Lonar name, logo and website content belong to Lonar Trading Company Limited or are used under licence. You may view and print pages for your own business use, but you may not copy or reuse them for other purposes without our written permission.</p>'),
     ('liability', 'Liability', f'<p>We take care to keep the website accurate and available, but we do not guarantee that it will be error-free or uninterrupted. To the extent permitted by law, we are not liable for any loss arising from reliance on website content. Nothing in these terms limits liability that cannot be limited under Nigerian law. {R("legal adviser to confirm wording")}</p>'),
     ('links', 'Links to other websites', '<p>Where we link to other websites, we are not responsible for their content or privacy practices.</p>'),
     ('law', 'Governing law', '<p>These terms are governed by the laws of the Federal Republic of Nigeria, and the Nigerian courts have jurisdiction over any dispute.</p>'),
     ('contact', 'Contact', f'<p>Questions about these terms: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>'),
    ]
    legal_page('terms.html', 'Terms of use', 'Terms of use', 'The terms that apply when you use the Lonar Trading Company Limited website.', s,
               'Terms of Use | Lonar Trading Company Limited', 'Terms of use for the Lonar Trading Company Limited website.')

def notfound():
    body = f'''
<section class="nf dark grain" aria-labelledby="nf-title">
  {REEL}
  <div class="in">
    <p class="code" aria-hidden="true">404</p>
    <h1 id="nf-title">This page could not be found.</h1>
    <p>The link may be out of date, or the page may have moved. Try one of these instead.</p>
    <div class="btn-row">
      <a class="btn btn--copper" href="index.html">Back to home {ARROW}</a>
      <a class="btn btn--ghost-light" href="products.html">View products</a>
      <a class="btn btn--ghost-light" href="contact.html#quote">Request a Quote</a>
    </div>
  </div>
</section>'''
    out = head('Page not found | Lonar Trading Company Limited', 'The page you were looking for could not be found.', '404.html', noindex=False)
    # GitHub Pages serves 404.html from any path, so links must be absolute to the site root.
    hdr = header(None, light=False)
    full = out + '\n<body>\n' + hdr + '\n<main id="main">\n' + body + '\n</main>\n' + footer() + '\n</body>\n</html>\n'
    full = full.replace('<head>', '<head>\n<base href="/lonar-website/">  <!-- [CHECK] change to <base href="/"> when the site moves to its own domain -->', 1)
    open(f'{ROOT}/404.html', 'w').write(full)
    print('wrote 404.html')

if __name__ == '__main__':
    privacy(); terms(); notfound()
