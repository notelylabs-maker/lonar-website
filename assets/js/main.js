/* Lonar Trading Company Limited: site behaviour.
   Plain JavaScript, no libraries. Motion uses transform / opacity / clip-path
   only, runs in requestAnimationFrame, and switches off for "reduce motion". */
(function () {
  'use strict';

  /* =====================================================================
     SETTINGS: the only lines most people will ever need to edit
     ===================================================================== */
  var CONFIG = {
    // Where quote requests are delivered.
    email: 'info@ltc-ltd.net',

    // Web3Forms access key (free at web3forms.com, sent to the inbox above).
    // While this is empty, the form opens the visitor's email app instead,
    // with the enquiry written out. It never pretends to have sent anything.
    // Web3Forms keys are designed to be public: they can only send to the
    // inbox they were created for.
    web3formsKey: '',

    // Privacy-friendly analytics. Leave provider empty to disable.
    // Only cookie-free providers are supported, so no consent banner is needed:
    //   provider: 'plausible', domain: 'www.example.com'
    //   provider: 'goatcounter', code: 'yourcode'
    //   provider: 'cloudflare', token: 'your-beacon-token'
    analytics: { provider: '', domain: '', code: '', token: '' }
  };

  var root = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var finePointer = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  var $ = function (s, el) { return (el || document).querySelector(s); };
  var $$ = function (s, el) { return Array.prototype.slice.call((el || document).querySelectorAll(s)); };
  var clamp = function (v, a, b) { return Math.max(a, Math.min(b, v)); };

  /* ---------- Intro curtain (home, first visit per session) ---------- */
  var curtain = $('.intro-curtain');
  var introMs = 0;
  if (curtain && !root.classList.contains('seen') && !reduce) {
    introMs = 1050;
    setTimeout(function () { root.classList.add('intro-done'); }, introMs);
    setTimeout(function () { if (curtain.parentNode) curtain.parentNode.removeChild(curtain); }, introMs + 1000);
    try { sessionStorage.setItem('lonar-intro', '1'); } catch (e) {}
  } else if (curtain) {
    curtain.parentNode.removeChild(curtain);
  }

  /* ---------- Ready state (lets hero text animate in) ---------- */
  function ready() { setTimeout(function () { document.body.classList.add('is-ready'); revealHero(); }, Math.max(0, introMs - 250)); }
  if (document.fonts && document.fonts.ready) {
    var t = setTimeout(ready, 600);
    document.fonts.ready.then(function () { clearTimeout(t); requestAnimationFrame(ready); });
  } else { ready(); }
  window.addEventListener('pageshow', function (e) { if (e.persisted) { root.classList.remove('is-leaving'); root.classList.add('arrived'); document.body.classList.add('is-ready'); } });
  if (root.classList.contains('arrive')) requestAnimationFrame(function () { requestAnimationFrame(function () { root.classList.add('arrived'); }); });

  /* ---------- Soft fade between pages ---------- */
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a || reduce || e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    if ((a.target && a.target !== '_self') || a.hasAttribute('download')) return;
    var url;
    try { url = new URL(a.href, location.href); } catch (err) { return; }
    if (url.origin !== location.origin || !/\.html?$|\/$/.test(url.pathname)) return;
    if (url.pathname === location.pathname) return;
    e.preventDefault();
    try { sessionStorage.setItem('lonar-wipe', '1'); } catch (err) {}
    root.classList.add('is-leaving');
    setTimeout(function () { location.href = url.href; }, 480);
  });

  /* ---------- Header ---------- */
  var header = $('.site-header');
  var lastY = window.scrollY;
  function onScrollHeader() {
    var y = window.scrollY;
    if (!header) return;
    header.classList.toggle('is-scrolled', y > 40);
    var menuOpen = document.body.classList.contains('menu-open');
    if (y > 520 && y > lastY + 4 && !menuOpen && !header.matches(':hover, :focus-within')) { header.classList.add('is-hidden'); document.body.classList.add('header-hidden'); }
    else if (y < lastY - 4 || y < 520) { header.classList.remove('is-hidden'); document.body.classList.remove('header-hidden'); }
    lastY = y;
  }
  window.addEventListener('scroll', onScrollHeader, { passive: true });
  onScrollHeader();
  if (header) header.addEventListener('focusin', function () { header.classList.remove('is-hidden'); });

  /* ---------- Mobile menu ---------- */
  var menuBtn = $('.menu-btn');
  var menu = $('#mobile-menu');
  var hideOnMenu = $$('main, .site-footer, .skip-link');
  function setMenu(open) {
    if (!menuBtn || !menu) return;
    document.body.classList.toggle('menu-open', open);
    menuBtn.setAttribute('aria-expanded', String(open));
    $('.menu-label', menuBtn).textContent = open ? 'Close' : 'Menu';
    hideOnMenu.forEach(function (el) { if (open) el.setAttribute('inert', ''); else el.removeAttribute('inert'); });
    if (open) { var first = $('a', menu); if (first) setTimeout(function () { first.focus(); }, 300); }
  }
  if (menuBtn && menu) {
    menuBtn.addEventListener('click', function () { setMenu(!document.body.classList.contains('menu-open')); });
    document.addEventListener('keydown', function (e) {
      if (!document.body.classList.contains('menu-open')) return;
      if (e.key === 'Escape') { setMenu(false); menuBtn.focus(); }
      if (e.key === 'Tab') {
        var f = [menuBtn].concat($$('a, button', menu));
        var i = f.indexOf(document.activeElement);
        if (e.shiftKey && i <= 0) { e.preventDefault(); f[f.length - 1].focus(); }
        else if (!e.shiftKey && i === f.length - 1) { e.preventDefault(); f[0].focus(); }
      }
    });
    $$('a', menu).forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });
    window.addEventListener('resize', function () { if (window.innerWidth >= 1024) setMenu(false); });
  }
  // Escape closes the products dropdown for keyboard users.
  $$('.has-dd').forEach(function (li) {
    li.addEventListener('keydown', function (e) { if (e.key === 'Escape') { var a = $('a.top', li); a.focus(); a.blur(); } });
  });

  /* ---------- Split headlines into masked lines ---------- */
  $$('[data-split]').forEach(function (el) {
    var lines = el.innerHTML.split(/<br\s*\/?>/i);
    el.innerHTML = lines.map(function (l, i) { return '<span class="ln"><span style="--l:' + i + '">' + l.trim() + '</span></span>'; }).join('');
    el.classList.add('split');
  });

  /* ---------- Stagger: children of [data-stagger] reveal one after another ---------- */
  $$('[data-stagger]').forEach(function (box) {
    var step = parseInt(box.getAttribute('data-stagger'), 10) || 70;
    Array.prototype.slice.call(box.children).forEach(function (c, i) {
      if (!c.hasAttribute('data-reveal')) c.setAttribute('data-reveal', '');
      c.style.setProperty('--d', i * step);
    });
  });

  /* ---------- Reveal on scroll ---------- */
  var heroSplits = $$('.hero .split, .page-hero .split');
  function revealHero() { heroSplits.forEach(function (el) { el.classList.add('in'); }); }
  var revealEls = $$('[data-reveal], .split, .flute.draw, .foot-word').filter(function (el) { return heroSplits.indexOf(el) < 0; });
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });
    revealEls.forEach(function (el) { io.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add('in'); });
    revealHero();
  }

  /* ---------- Scroll-linked effects run on the shared engine in motion.js:
     positions are cached, so scrolling never forces a layout recalculation. ---------- */
  var LS = window.LonarScroll || { measure: function () {}, update: function () {}, pageTop: function () { return 0; }, vh: function () { return window.innerHeight; }, vw: function () { return window.innerWidth; } };

  /* Rotating reel motif: only spins while on screen */
  if ('IntersectionObserver' in window && !reduce) {
    var rio = new IntersectionObserver(function (es) { es.forEach(function (en) { en.target.classList.toggle('spin', en.isIntersecting); }); });
    $$('.reel-bg').forEach(function (r) { rio.observe(r); });
  }

  /* Pause looping animations (hero zoom, slideshow progress, marquee) while they are off screen */
  if ('IntersectionObserver' in window) {
    var oio = new IntersectionObserver(function (es) { es.forEach(function (en) { en.target.classList.toggle('offscreen', !en.isIntersecting); }); });
    $$('.hero, .marquee, .chain-sec, .cta').forEach(function (el) { oio.observe(el); });
  }

  /* Word-by-word statement */
  $$('[data-scrub]').forEach(function (el) {
    var txt = el.textContent.trim();
    var words = txt.split(/\s+/);
    var strongFrom = txt.indexOf('paper and paper-related');
    el.setAttribute('aria-label', txt);
    var html = '', pos = 0;
    words.forEach(function (w) {
      var at = txt.indexOf(w, pos); pos = at + w.length;
      var hot = strongFrom > -1 && at >= strongFrom - 1 && at < strongFrom + 'paper and paper-related raw materials'.length;
      html += '<span class="w" aria-hidden="true">' + (hot ? '<strong>' + w + '</strong>' : w) + '</span> ';
    });
    el.innerHTML = html;
    el.classList.add('scrub');
    var ws = $$('.w', el);
    if (reduce) { ws.forEach(function (w) { w.classList.add('on'); }); return; }
    var top = 0, h = 0, lastN = -1;
    LS.measure(function () { top = LS.pageTop(el); h = el.offsetHeight; lastN = -1; });
    LS.update(function (y) {
      var vh = LS.vh(), rt = top - y;
      if (rt > vh || rt + h < 0) return;
      var n = Math.round(clamp((vh * 0.88 - rt) / (h + vh * 0.35), 0, 1) * ws.length);
      if (n === lastN) return; lastN = n;
      ws.forEach(function (w, i) { w.classList.toggle('on', i < n); });
    });
  });

  /* ---------- Hero slideshow ---------- */
  var slides = $$('.hero-slides figure');
  var tabs = $$('.slide-tab');
  if (slides.length > 1) {
    var cur = 0, timer = null, SLIDE_MS = 7000;
    document.documentElement.style.setProperty('--slide-ms', SLIDE_MS + 'ms');
    var show = function (n) {
      cur = (n + slides.length) % slides.length;
      slides.forEach(function (s, i) { s.classList.toggle('on', i === cur); });
      tabs.forEach(function (t, i) { t.classList.toggle('on', i === cur); t.setAttribute('aria-pressed', String(i === cur)); });
    };
    var heroEl = $('.hero');
    var play = function () { clearInterval(timer); if (!reduce) timer = setInterval(function () { if (!heroEl || !heroEl.classList.contains('offscreen')) show(cur + 1); }, SLIDE_MS); };
    tabs.forEach(function (t, i) { t.addEventListener('click', function () { show(i); play(); }); });
    document.addEventListener('visibilitychange', function () { if (document.hidden) clearInterval(timer); else play(); });
    show(0); play();
    if (reduce) root.classList.add('paused');
  }

  /* ---------- Product showcase: sticky frame follows the list ---------- */
  var sc = $('.showcase');
  if (sc) {
    var items = $$('.sc-item', sc);
    var frameImgs = $$('.sc-frame img', sc);
    var capN = $('.sc-cap .n', sc), capT = $('.sc-name', sc), capK = $('.sc-kind', sc);
    var active = 0;
    var setActive = function (i) {
      if (i === active) return;
      frameImgs.forEach(function (im, j) { im.classList.remove('was'); if (j === active) im.classList.add('was'); im.classList.toggle('on', j === i); });
      items.forEach(function (it, j) { it.classList.toggle('on', j === i); });
      active = i;
      if (capN) { capN.textContent = '0' + (i + 1); capT.innerHTML = $('.t', items[i]).innerHTML; capK.textContent = items[i].getAttribute('data-cap'); }
    };
    items.forEach(function (it, i) {
      it.addEventListener('pointerenter', function () { if (finePointer) setActive(i); });
      it.addEventListener('focusin', function () { setActive(i); });
    });
    var centers = [], scTop = 0, scH = 0;
    LS.measure(function () { scTop = LS.pageTop(sc); scH = sc.offsetHeight; centers = items.map(function (it) { return LS.pageTop(it) + it.offsetHeight / 2; }); });
    LS.update(function (y) {
      if (LS.vw() < 960) return;
      var mid = y + LS.vh() * 0.5;
      if (mid < scTop || mid > scTop + scH) return;
      var best = 0, bd = 1e9;
      centers.forEach(function (c, i) { var d = Math.abs(c - mid); if (d < bd) { bd = d; best = i; } });
      setActive(best);
    });
  }

  /* ---------- Board anatomy: wall type, exploded view, layer highlight ---------- */
  var fig = $('.board-fig');
  if (fig) {
    var b3 = $('.board3d', fig), anat = fig.closest('.anatomy');
    var btns = $$('.layer-btn', anat);
    var pick = function (target) {
      fig.classList.toggle('focus', !!target);
      $$('[data-layer]', fig).forEach(function (el) { el.classList.toggle('hl', el.getAttribute('data-layer') === target); });
      btns.forEach(function (bt) { var on = bt.getAttribute('data-target') === target; bt.classList.toggle('on', on); bt.setAttribute('aria-pressed', String(on)); });
    };
    var locked = null;
    btns.forEach(function (bt) {
      var tg = bt.getAttribute('data-target');
      bt.addEventListener('click', function () { locked = locked === tg ? null : tg; pick(locked); });
      bt.addEventListener('pointerenter', function () { if (finePointer) pick(tg); });
      bt.addEventListener('pointerleave', function () { if (finePointer) pick(locked); });
    });
    $$('[data-wall]', anat).forEach(function (wb) {
      wb.addEventListener('click', function () {
        var dbl = wb.getAttribute('data-wall') === 'double';
        b3.classList.toggle('double', dbl); b3.classList.toggle('single', !dbl);
        anat.classList.toggle('is-double', dbl);
        $$('[data-wall]', anat).forEach(function (x) { x.setAttribute('aria-pressed', String(x === wb)); });
        if (!dbl && locked === 'middle') { locked = null; pick(null); }
      });
    });
    var ex = $('[data-explode]', anat);
    if (ex) ex.addEventListener('click', function () {
      var exploded = ex.getAttribute('aria-pressed') !== 'true';
      ex.setAttribute('aria-pressed', String(exploded));
      b3.classList.toggle('assembled', !exploded);
    });
  }

  /* ---------- Reel spec drawing: hover a spec row to highlight its dimension ---------- */
  var reelFig = $('.reel-fig');
  if (reelFig) {
    var showDim = function (d) {
      reelFig.classList.toggle('focus', !!d);
      $$('.dims [data-dim]', reelFig).forEach(function (g) { g.classList.toggle('hl', g.getAttribute('data-dim') === d || (d === 'width' && g.getAttribute('data-dim') === 'diameter')); });
    };
    $$('.kv [data-dim]').forEach(function (row) {
      row.addEventListener('pointerenter', function () { showDim(row.getAttribute('data-dim')); });
      row.addEventListener('pointerleave', function () { showDim(null); });
    });
  }

  /* ---------- Supply chain: pinned scroll story ---------- */
  var chain = $('.chain-sec');
  if (chain) {
    var stages = $$('.chain-stage', chain);
    var bgs = $$('.chain-bg img', chain);
    var line = $('.chain-line', chain);
    var cpN = $('.cp-n', chain), big = $('.chain-big', chain);
    var last = -1;
    var setStage = function (n) {
      if (n === last) return; last = n;
      stages.forEach(function (s, i) { s.classList.toggle('on', i === n); s.classList.toggle('past', i < n); });
      bgs.forEach(function (b, i) { b.classList.toggle('on', i === n); });
      if (cpN) cpN.textContent = '0' + (n + 1);
      if (big) big.textContent = '0' + (n + 1);
    };
    var cTop = 0, cH = 0, sTops = [];
    var lineFill = line && line.querySelector('i'), lineDot = line && line.querySelector('b');
    LS.measure(function () { cTop = LS.pageTop(chain); cH = chain.offsetHeight; sTops = stages.map(function (st) { return LS.pageTop(st); }); });
    LS.update(function (y) {
      var vh = LS.vh(), r = cTop - y;
      if (r + cH < -vh || r > vh * 2) return;
      var pinned = LS.vw() >= 1024 && !root.classList.contains('still');
      if (pinned) {
        var p = clamp(-r / (cH - vh), 0, 1);
        if (lineFill) lineFill.style.transform = 'scaleX(' + p.toFixed(4) + ')';
        if (lineDot) lineDot.style.transform = 'translate3d(' + (p * 100).toFixed(3) + '%,0,0)';
        setStage(Math.min(stages.length - 1, Math.floor(p * stages.length * 0.999)));
      } else {
        var mid = y + vh * 0.55, n = 0;
        sTops.forEach(function (t, i) { if (t < mid) n = i; });
        setStage(n);
      }
    });
  }

  /* ---------- Industries gallery ---------- */
  var gal = $('.gallery');
  if (gal) {
    var prev = $('.gal-ctrl .prev'), next = $('.gal-ctrl .next'), bar = $('.gal-progress i');
    var step = function () { var c = $('.g-card', gal); return c ? c.getBoundingClientRect().width + 20 : 300; };
    var upd = function () {
      var max = gal.scrollWidth - gal.clientWidth;
      if (prev) prev.disabled = gal.scrollLeft < 4;
      if (next) next.disabled = gal.scrollLeft > max - 4;
      if (bar) bar.style.setProperty('--g', ((gal.scrollLeft + gal.clientWidth) / gal.scrollWidth).toFixed(3));
    };
    if (prev) prev.addEventListener('click', function () { gal.scrollBy({ left: -step(), behavior: reduce ? 'auto' : 'smooth' }); });
    if (next) next.addEventListener('click', function () { gal.scrollBy({ left: step(), behavior: reduce ? 'auto' : 'smooth' }); });
    gal.addEventListener('scroll', function () { requestAnimationFrame(upd); }, { passive: true });
    window.addEventListener('resize', upd);
    upd();
    // Drag to scroll with a mouse (touch already scrolls natively).
    var down = false, sx = 0, sl = 0, moved = 0;
    gal.addEventListener('pointerdown', function (e) { if (e.pointerType !== 'mouse') return; down = true; moved = 0; sx = e.clientX; sl = gal.scrollLeft; });
    window.addEventListener('pointermove', function (e) { if (!down) return; var dx = e.clientX - sx; moved = Math.max(moved, Math.abs(dx)); if (moved > 6) gal.classList.add('dragging'); gal.scrollLeft = sl - dx; });
    window.addEventListener('pointerup', function () { if (!down) return; down = false; setTimeout(function () { gal.classList.remove('dragging'); }, 0); });
    gal.addEventListener('click', function (e) { if (moved > 6) { e.preventDefault(); e.stopPropagation(); } }, true);
    gal.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') { e.preventDefault(); next.click(); } if (e.key === 'ArrowLeft') { e.preventDefault(); prev.click(); } });
  }

  /* ---------- Process ticks (reuse reveal) ---------- */

  /* ---------- Products sub-navigation ---------- */
  var subLinks = $$('.subnav a');
  if (subLinks.length && 'IntersectionObserver' in window) {
    var map = {};
    subLinks.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
    var sio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        subLinks.forEach(function (a) { a.classList.remove('on'); });
        var a = map[en.target.id];
        if (a) { a.classList.add('on'); var ul = a.closest('ul'); if (ul.scrollWidth > ul.clientWidth) ul.scrollTo({ left: a.parentNode.offsetLeft - 16, behavior: 'smooth' }); }
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    Object.keys(map).forEach(function (id) { var s = document.getElementById(id); if (s) sio.observe(s); });
  }

  /* ---------- Year ---------- */
  $$('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });


  /* =====================================================================
     QUOTE FORM
     ===================================================================== */
  var form = $('#quote-form');
  if (form) {
    var started = Date.now();
    var status = $('.form-status', form.parentNode);
    var btn = $('button[type="submit"]', form);
    var catSel = form.elements.category;
    var prodSel = form.elements.product;
    var condPaper = $('[data-cond="paper"]', form);
    var condAgri = $('[data-cond="agri"]', form);

    var PRODUCTS = {
      'Paper grades': ['Kraftliner', 'Testliner', 'White Top Testliner', 'Fluting paper', 'Other paper grade'],
      'Packaging board and materials': ['Packaging board', 'Paperboard', 'Carton-making materials', 'Corrugated packaging materials', 'Other board grade'],
      'Agricultural commodities': ['Maize', 'Selected grains'],
      'Other / not sure': ['Not sure yet']
    };
    var updateConditional = function () {
      var c = catSel.value;
      var paper = c === 'Paper grades' || c === 'Packaging board and materials';
      if (condPaper) { condPaper.hidden = !paper; $$('input', condPaper).forEach(function (i) { i.disabled = !paper; }); }
      if (condAgri) { condAgri.hidden = c !== 'Agricultural commodities'; $$('input', condAgri).forEach(function (i) { i.disabled = c !== 'Agricultural commodities'; }); }
    };
    var fillProducts = function (selected) {
      var list = PRODUCTS[catSel.value] || [];
      prodSel.innerHTML = '<option value="">' + (list.length ? 'Select a product' : 'Choose category first') + '</option>' +
        list.map(function (p) { return '<option' + (p === selected ? ' selected' : '') + '>' + p + '</option>'; }).join('');
      prodSel.disabled = !list.length;
      updateConditional();
    };
    catSel.addEventListener('change', function () { fillProducts(); });

    var params = new URLSearchParams(location.search);
    var want = params.get('product');
    if (want) Object.keys(PRODUCTS).forEach(function (c) { if (PRODUCTS[c].indexOf(want) > -1) catSel.value = c; });
    fillProducts(want);

    var rules = {
      name: function (v) { return v.length >= 2 || 'Please enter your full name.'; },
      company: function (v) { return v.length >= 2 || 'Please enter your company name.'; },
      email: function (v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v) || 'Please enter a valid email address, e.g. name@company.com.'; },
      phone: function (v) { return !v || /^[+()\d\s-]{7,20}$/.test(v) || 'Please enter a valid phone number, or leave it blank.'; },
      category: function (v) { return !!v || 'Please choose a product category.'; },
      product: function (v) { return !!v || 'Please choose a product.'; },
      gsm: function (v) { return !v || /^[\d\s.,\-–/a-zA-Z]{1,40}$/.test(v) || 'Please enter the basis weight, e.g. 150 or 125–175.'; },
      quantity: function (v) { return v.length >= 1 || 'Please give an approximate quantity (e.g. 50 tonnes).'; },
      location: function (v) { return v.length >= 2 || 'Please tell us the delivery city or state.'; },
      privacy: function (v, el) { return el.checked || 'Please confirm you have read the privacy policy.'; }
    };
    var check = function (el) {
      var rule = rules[el.name];
      if (!rule || el.disabled) return true;
      var res = rule((el.value || '').trim(), el);
      var field = el.closest('.field') || el.closest('.consent');
      var err = document.getElementById(el.getAttribute('aria-describedby'));
      if (res === true) { if (field) field.classList.remove('invalid'); el.removeAttribute('aria-invalid'); if (err) err.textContent = ''; return true; }
      if (field) field.classList.add('invalid');
      el.setAttribute('aria-invalid', 'true');
      if (err) err.textContent = res;
      return false;
    };
    $$('input, select, textarea', form).forEach(function (el) {
      el.addEventListener('blur', function () { if (el.value || el.closest('.invalid')) check(el); });
      el.addEventListener('input', function () { if (el.closest('.invalid')) check(el); });
      el.addEventListener('change', function () { if (el.closest('.invalid')) check(el); });
    });

    var say = function (kind, html) {
      status.className = 'form-status show ' + kind;
      status.innerHTML = html;
      status.setAttribute('tabindex', '-1');
      status.focus();
    };
    var val = function (k) { var el = form.elements[k]; return el && !el.disabled ? (el.value || '').trim().slice(0, 4000) : ''; };

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      status.className = 'form-status';
      var bad = $$('input, select, textarea', form).filter(function (el) { return rules[el.name] && !check(el); });
      if (bad.length) { bad[0].focus(); return; }

      // Spam protection: hidden honeypot, minimum fill time, one send per minute per browser.
      if (form.elements.website && form.elements.website.value) return;
      if (Date.now() - started < 3000) { say('bad', 'That was very quick. Please check your details and press send again.'); started = 0; return; }
      try {
        var lastSent = +localStorage.getItem('lonar-quote-sent') || 0;
        if (Date.now() - lastSent < 60000) { say('info', 'You sent a request a moment ago. Please wait a minute before sending another, or email <a href="mailto:' + CONFIG.email + '">' + CONFIG.email + '</a>.'); return; }
      } catch (err) {}

      var d = {
        name: val('name'), company: val('company'), email: val('email'), phone: val('phone'),
        category: val('category'), product: val('product'), gsm: val('gsm'), size: val('size'), quality: val('quality'),
        quantity: val('quantity'), location: val('location'), message: val('message')
      };
      var lines = [
        ['Full name', d.name], ['Company', d.company], ['Email', d.email], ['Telephone', d.phone],
        ['Product category', d.category], ['Product', d.product], ['Basis weight (GSM)', d.gsm], ['Reel width / sheet size', d.size],
        ['Quality requirements', d.quality], ['Quantity', d.quantity], ['Delivery location', d.location], ['Message', d.message]
      ].filter(function (l) { return l[1]; });
      var subject = 'Quote request: ' + d.product + ' (' + d.company + ')';

      if (!CONFIG.web3formsKey) {
        var body = 'Request for quotation, via the Lonar website\n\n' + lines.map(function (l) { return l[0] + ': ' + l[1]; }).join('\n');
        say('info', '<strong>Your email app should now open</strong> with your enquiry written out to ' + CONFIG.email + '. Please press send there to deliver it. If nothing opened, email us directly at <a href="mailto:' + CONFIG.email + '">' + CONFIG.email + '</a>.');
        window.location.href = 'mailto:' + CONFIG.email + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
        return;
      }

      form.classList.add('is-sending');
      btn.disabled = true;
      var payload = { access_key: CONFIG.web3formsKey, subject: subject, from_name: 'Lonar website', replyto: d.email, botcheck: '' };
      lines.forEach(function (l) { payload[l[0]] = l[1]; });
      var ctrl = 'AbortController' in window ? new AbortController() : null;
      var timer = setTimeout(function () { if (ctrl) ctrl.abort(); }, 20000);
      fetch('https://api.web3forms.com/submit', {
        method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify(payload), signal: ctrl ? ctrl.signal : undefined
      }).then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
        .then(function (res) {
          if (!(res.ok && res.j && res.j.success)) throw new Error((res.j && res.j.message) || 'Send failed');
          try { localStorage.setItem('lonar-quote-sent', String(Date.now())); } catch (err) {}
          form.reset(); fillProducts();
          say('ok', '<strong>Thank you, your request has been sent.</strong> We will reply to ' + d.email.replace(/</g, '') + ' as soon as possible.');
        })
        .catch(function () {
          say('bad', '<strong>Sorry, your request could not be sent.</strong> Please try again in a moment, or email us directly at <a href="mailto:' + CONFIG.email + '">' + CONFIG.email + '</a>.');
        })
        .then(function () { clearTimeout(timer); form.classList.remove('is-sending'); btn.disabled = false; });
    });
  }

  /* =====================================================================
     ANALYTICS (cookie-free providers only, off until configured)
     ===================================================================== */
  (function () {
    var a = CONFIG.analytics || {};
    var s = document.createElement('script');
    s.defer = true;
    if (a.provider === 'plausible' && a.domain) { s.src = 'https://plausible.io/js/script.js'; s.setAttribute('data-domain', a.domain); }
    else if (a.provider === 'goatcounter' && a.code) { s.src = 'https://gc.zgo.at/count.js'; s.setAttribute('data-goatcounter', 'https://' + a.code + '.goatcounter.com/count'); }
    else if (a.provider === 'cloudflare' && a.token) { s.src = 'https://static.cloudflareinsights.com/beacon.min.js'; s.setAttribute('data-cf-beacon', JSON.stringify({ token: a.token })); }
    else return;
    document.head.appendChild(s);
  })();
})();
