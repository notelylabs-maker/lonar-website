# Lonar Trading Company Limited: website

This is the website for Lonar Trading Company Limited. It is plain HTML, CSS and a little JavaScript.
There is nothing to install and no "build step": every page is an ordinary file you can open and edit
in any text editor (Notepad works; the free **Visual Studio Code** is nicer).

## What's where

| File or folder | What it is |
|---|---|
| `index.html` | Home page |
| `about.html`, `products.html`, `industries.html`, `services.html`, `agriculture.html`, `contact.html` | The main pages |
| `privacy.html`, `terms.html` | Privacy policy and terms of use |
| `404.html` | The "page not found" page |
| `assets/css/style.css` | All the styling. Colours, fonts and spacing are at the very top, under `:root` |
| `assets/js/main.js` | Menu, reveals, slideshow, product showcase, supply-chain story and the quote form. Settings (email, form key, analytics) are at the top |
| `assets/js/motion.js` | Extra motion: reading progress, section rail, cursor label, magnetic buttons, expanding image |
| `assets/images/photos/` | Website photos (each in three sizes) |
| `assets/images/brand/` | Logo files: `lonar-logo.svg` (dark, for light backgrounds), `lonar-logo-light.svg` (for dark backgrounds), `lonar-mark*.svg` (icon only), plus transparent PNG copies for documents and email signatures |
| `assets/images/og-image.jpg` | The preview picture shown when the site is shared on WhatsApp, LinkedIn, etc. |
| `sitemap.xml`, `robots.txt` | Files that help Google find the pages |

## How to change text

1. Open the page's `.html` file in a text editor.
2. Use **Find** (Ctrl+F) to search for the words you want to change.
3. Change only the words between the tags. For example, in `<p>Old words</p>`, edit just "Old words".
4. Save, then open the file in your browser to check it.

**The header, menu and footer appear on every page.** If you change something there (for example a
phone number), use your editor's **Find in files** (Ctrl+Shift+F in VS Code) to change it everywhere.

## Phone and WhatsApp (currently switched off)

The site shows **no phone number or WhatsApp button** until Lonar's own new number is registered and active.
When it is ready, search all files for `[CHECK] New Lonar phone` and add the number where each note says.

The email address can be changed with Find in files (and in `email` at the top of `assets/js/main.js`).

## How to add opening hours or other missing details

Search all files for `[CHECK]`. Each one is a note hidden in the code showing exactly where a missing
detail goes and what to paste. Replace the note with the real line. `CHECKLIST.md` lists them all.

## How to make the quote form send emails

At the moment the form opens the visitor's email app with their enquiry already written out, addressed to info@ltc-ltd.net. It never claims to have sent anything itself.
To have enquiries delivered automatically:

1. Go to **web3forms.com**, enter info@ltc-ltd.net, and they will email a free "access key" to that inbox.
2. In `assets/js/main.js`, paste it between the quotes on the line `web3formsKey: '',`. (This key is designed to be public: it can only send to that one inbox.)
3. Save and publish. Send yourself a test enquiry.

Spam protection: a hidden "honeypot" field, a minimum time before sending, and Web3Forms' own server-side filtering.

## Analytics

Off by default. To switch on a cookie-free provider (so no cookie banner is needed), fill in `analytics` at the top of `assets/js/main.js`.

## How to swap a photo

Each photo is saved in three widths (640, 1080 and 1600 pixels wide) as `.webp` files, for example
`kraft-rolls-green-640.webp`, `-1080.webp` and `-1600.webp`.

- **Easiest:** make three versions of your new photo at those widths, save them as WebP with exactly the
  same names, and replace the old files. (Free tool: squoosh.app)
- Then update the image description (`alt="..."`) in the page so it describes the new photo.

The current photos are free stock photos from Pexels (see `assets/images/photos/CREDITS.md`).
Real photos of Lonar's stock, warehouse or team will make the site more convincing. Swap them in when you have them.

## Prices

The site does not show prices. Prices are given in each quotation.

## Colours and fonts

At the top of `assets/css/style.css`:

- `--navy: #0C2541` is the logo midnight navy; `--navy-deep` is used for dark sections.
- `--copper: #C27A45` is the logo copper (`--copper-grad` is the copper gradient used on highlights).
- Ivory `#F6F2EA` and white are the light backgrounds.
- Headings use the **Archivo** font and body text uses **Inter** (both free, open-licence fonts stored in `assets/fonts`). Sizes are in `--fs-*`.

## After changing CSS or JavaScript

Pages load `style.css?v=8`, `main.js?v=8` and so on. After editing a CSS or JS file, raise `ASSET_V` in `tools/build/common.py` (8 to 9) and rebuild, so visitors' browsers fetch the new files instead of cached old ones.

## Publishing changes

The site is hosted free on GitHub Pages. After you change files:

1. Commit your changes and push them to the `main` branch on GitHub (GitHub Desktop makes this point-and-click).
2. GitHub updates the live site automatically within a minute or two.

## Rebuilding pages and checks

Pages are generated by `tools/build/` (one file per group of pages; shared header, footer and head in `common.py`). Edit the content there, then run from the repo root:

```
python3 tools/build/home.py && python3 tools/build/products.py && python3 tools/build/pages.py && python3 tools/build/legal.py
python3 tools/check_site.py    # must say 0 issues
python3 tools/contrast.py      # every pair must PASS
```

The build needs Pillow (`pip install pillow`). To bump asset versions, change `ASSET_V` in `tools/build/common.py` and rebuild. Small text fixes can still be made straight in the HTML, but copy them into `tools/build/` too or the next rebuild will undo them.

Design direction: `DESIGN.md`. Latest audit: `AUDIT.md`.

## For developers

The pages were generated from templates kept outside this repository. The HTML in this repository is
the source of truth: edit it directly. The header, mobile menu and footer are repeated on every page.
No build step, frameworks or external scripts: fonts are self-hosted and all JavaScript is in `main.js`.
