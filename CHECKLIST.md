# Things to confirm with Lonar

Search the files for `[CHECK]` to find where each missing detail goes.

## Done (December 2026 redesign)

- [x] **Positioning:** paper and paper-related raw materials are the primary business; agricultural commodities (maize, selected grains) are secondary. Construction, housekeeping, spare parts and other general-trading lines removed everywhere.
- [x] **Logo:** redrawn with the chevrons pointing **upwards**. SVG + transparent PNG, horizontal logo and icon-only mark, light and dark versions, favicon set (`assets/images/brand/`, `favicon.*`, `icon-*.png`).
- [x] **Map:** the old map pin resolved to Fraser Suites. Map and "Get directions" links removed; the contact page shows the address only.
- [x] **Pages:** Home, About, Products, Industries, Services, Agricultural commodities, Contact / Request a Quote, Privacy, Terms, 404.
- [x] **Quote form:** all requested fields, validation, spam protection (hidden honeypot + minimum fill time + Web3Forms server-side filtering), loading, success and error states. Never shows "sent" unless delivery is confirmed.
- [x] **No invented facts:** no founding date, statistics, testimonials, certifications, partners, warehousing or shipping claims. No prices, GSM or stock levels published.

- [x] **Visual upgrade (Dec 2026):** cinematic full-bleed hero slideshow, paper-reel motif, intro animation, word-by-word statement, live product showcase, interactive corrugated-board diagram, pinned scroll "Between the mill and the production line" story, swipeable industries gallery, photo heroes on inner pages, Products dropdown menu.
- [x] **Quote form:** conditional fields (GSM and reel/sheet size for paper and board; quality for agricultural commodities), required delivery location, one-request-per-minute limit per browser.

## Needed before launch

- [ ] **Web3Forms access key** (free; Web3Forms also does the server-side checks and spam filtering, since GitHub Pages has no server of its own): go to web3forms.com with info@ltc-ltd.net, get the key emailed to that inbox, and paste it into `web3formsKey` in `assets/js/main.js`. Until then the form opens the visitor's email app with the enquiry written out.
- [ ] **Verified office location:** "Plot 294, Leventis Close, CBD, Abuja" resolves on Google Maps to Fraser Suites. Confirm whether Lonar's office is inside that building (and which floor/suite), or send the correct address and map coordinates. A map will only be added once verified.
- [ ] **Domain:** does Lonar own ltc-ltd.net? Then follow DOMAIN-SETUP.md.
- [ ] **Privacy policy and terms** reviewed by Lonar's legal adviser (items marked "For review" on those pages).

## Please confirm / send

- [ ] **Paper grades actually traded:** kraftliner (brown; white-top on request), testliner, white top testliner, fluting (recycled; semi-chemical on request), packaging board (folding boxboard / coated board), paperboard (solid and grey board). Remove any Lonar does not trade.
- [ ] **Agricultural commodities:** maize confirmed. Which other grains should be named?
- [ ] **Photos:** a maize / grain photo for the agricultural section (currently an illustration). Real photos of Lonar's stock or deliveries, if any.
- [ ] **New Lonar phone / WhatsApp number** once registered. Add where the `[CHECK] New Lonar phone` notes are.
- [ ] **Opening hours** (footer and contact page).
- [ ] **Analytics:** if wanted, choose a cookie-free provider (Plausible, GoatCounter or Cloudflare Web Analytics) and fill in `analytics` in `assets/js/main.js`. No cookie banner is needed for these.
- [ ] Social media: none for now.
