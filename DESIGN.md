# Lonar Trading Company Limited: design direction

Locked direction for every future change (Website Studio Playbook §1.4 format). Change it only when the client asks.

**Design Read:** B2B supplier site for factory procurement and production managers in Nigeria, with a precise industrial language, leaning toward editorial layouts, technical diagrams and calm, authored motion.
**Visitor mode:** Persuade. **Dials:** Variance 5 · Motion 5 · Density 4. **Motion level:** 2 (Crafted), with two owner-requested Level 3 touches (cursor "View" label over product titles/photos, magnetic CTA orb). **Tier:** Professional.

## 1. Visual theme & atmosphere
Light, warm and exact: ivory paper tones, midnight navy type, a single copper accent. Photography of reels, board and freight. One deliberate dark chapter (the supply-chain story) plus the photo hero, closing CTA band and footer.

## 2. Color
| Token | Hex | Role |
|---|---|---|
| `--navy` | #0C2541 | Headings, primary buttons, logo |
| `--navy-deep` | #08182D | Dark chapter, CTA band |
| `--navy-ink` | #050F1D | Footer |
| `--copper` | #C27A45 | Accent: rules, primary button, highlights |
| `--copper-light` | #E2A574 | Copper on navy |
| `--copper-text` | #965629 | Small copper text on light (AA) |
| `--ivory` | #F6F2EA | Page background |
| `--stone` | #ECE6DA | Diagram panels, secondary sections |
Highlighted words are **solid** copper (no gradient text). Run `python3 tools/contrast.py` after any palette change.

## 3. Typography
Archivo (display, light 300 headlines, sentence case) + Inter (body 16px+). Hero headline 2 lines max. Small uppercase labels: at most one per three sections (kept: hero, supply chain, CTA).

## 4. Spacing & grid
Container max 1320px, gutter clamp(18px, 4vw, 56px), section padding clamp(80px, 10vw, 150px). Square corners (2px).

## 5. Layout & composition (home)
Photo slideshow hero → product marquee → statement + overlapping photos → expanding warehouse image → half-bleed "Paper first" → sticky product showcase → 3D board diagram (stone) → pinned supply-chain story (dark) → industries gallery → 4-step process → principles list → agriculture (secondary) → CTA band.

## 6. Components
Buttons (navy, copper, ghost), copper orb CTA, editorial lists with thin rules, product rows with sticky photo frame, 3D corrugated board (`tools/build/visuals.py`), paper-reel spec drawing, flute profiles, comparison table, FAQ list, quote form with conditional fields.

## 7. Motion & interaction
Engine: `assets/js/motion.js` (measure once, scrollY only). Focal moments: hero load (masked lines, scale-in slideshow), expanding image, board assembling, supply-chain line, copper image wipes. Body text simply appears. Page wipe with the logo mark between pages. Everything static for reduced motion; no pinning/parallax on phones.

## 8. Voice & brand
Plain, specific, true. "Request a Quote" is the only CTA label. No em dashes, no middle-dot strings, no unconfirmed numbers or promises.

## 9. Anti-patterns (do not add)
Gradient text, eyebrows on every section, 01/02/03 on things that aren't sequences, fake stats or testimonials, scroll cues, random dark sections, blur/blend/grain effects, a map before the address is verified.
