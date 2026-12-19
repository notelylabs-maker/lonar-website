# Lonar audit against the Website Studio Playbook v1.3 (20 Dec 2026)

Run with the redesign-existing-projects method (scan → diagnose → targeted fixes, no rewrite).

| Finding (Playbook section) | Fix |
|---|---|
| Eyebrow labels above nearly every heading (§3.5, §3.9) | Kept 3 on the home page (hero, supply chain, CTA), removed the rest site-wide |
| Copper gradient text (§3.5, §4.2) | Solid copper highlights |
| Numbers 01-06 on products, principles, industries, services, categories (§3.5) | Removed; kept only on real sequences (process steps, supply-chain stages, slideshow) |
| Middle-dot strings ("A · B") and an en dash range in copy (§3.9, §12) | Replaced with commas / hyphen |
| Hero: 3-4 line headline, 27-word supporting line, "Scroll" cue (§3.10, §3.9) | 2-line headline, 13-word supporting line, cue removed |
| Dark sections alternating with light (theme lock, §3.11) | Marquee, Paper first, Inside a box and Why Lonar moved to light; the supply-chain story is the one dark chapter |
| Every paragraph and section heading animated in (§7.5) | Body text simply appears; line-split only on hero, supply chain and CTA; reveals shortened to 450ms / 14px |
| Text links with glued arrows (§3.9) | Underline links; arrows only on buttons |
| No "give something useful" content (§3.12 reciprocity) | Added "Kraftliner or testliner?" buyer's guide on Products |
| No plain-answers section (REF-07) | Added "Straight answers." on Contact |
| robots.txt allowed crawling during preview (§14.1) | Disallow during preview; meta robots "noindex, nofollow" |
| No repo tooling / design record (§9.4, §1.4) | Added tools/check_site.py, contrast.py, images.py, tools/build/ (page generator), DESIGN.md |
| Browser surfaces untinted (§19.3c) | accent-color, caret-color, scrollbar-color, touch-action |

Kept on purpose: cursor "View" label and magnetic CTA (owner asked for them), page-transition wipe, 3D board, reel and flute diagrams, pinned supply-chain story, copper image wipes.

Not done (needs the client): Web3Forms key, verified address/map, domain, legal review, grade confirmation, phone/hours, original logo files, real photos, analytics decision.
