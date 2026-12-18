/* Lonar Trading Company Limited: site behaviour.
   Plain JavaScript, no libraries. Motion uses transform / opacity / clip-path
   only and switches off when the visitor prefers reduced motion. */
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
    // Note: Web3Forms keys are designed to be public; they only allow
    // sending to the inbox they were created for.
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

  /* ---------- Ready state (lets the hero animate in) ---------- */
  function ready() { document.body.classList.add('is-ready'); }
  if (document.fonts && document.fonts.ready) {
    var t = setTimeout(ready, 500);
    document.fonts.ready.then(function () { clearTimeout(t); requestAnimationFrame(ready); });
  } else { ready(); }
  window.addEventListener('pageshow', function (e) { if (e.persisted) { root.classList.remove('is-leaving'); ready(); } });

  /* ---------- Soft fade between pages ---------- */
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a || reduce || e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    if ((a.target && a.target !== '_self') || a.hasAttribute('download')) return;
    var url;
    try { url = new URL(a.href, location.href); } catch (err) { return; }
    if (url.origin !== location.origin || !/\.html?$|\/$/.test(url.pathname)) return;
    if (url.pathname === location.pathname) return; // same page (incl. anchors)
    e.preventDefault();
    root.classList.add('is-leaving');
    setTimeout(function () { location.href = url.href; }, 260);
  });

  /* ---------- Header ---------- */
  var header = $('.site-header');
  var lastY = window.scrollY;
  function onScrollHeader() {
    var y = window.scrollY;
    if (!header) return;
    header.classList.toggle('is-scrolled', y > 24);
    var hide = y > 480 && y > lastY + 2 && !document.body.classList.contains('menu-open');
    var show = y < lastY - 2 || y < 480;
    if (hide) { header.classList.add('is-hidden'); document.body.classList.add('header-hidden'); }
    else if (show) { header.classList.remove('is-hidden'); document.body.classList.remove('header-hidden'); }
    lastY = y;
  }
  window.addEventListener('scroll', onScrollHeader, { passive: true });
  onScrollHeader();
  // Keep the header visible while keyboard users tab through it.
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
      if (e.key === 'Tab') { // keep focus inside header + menu
        var f = [menuBtn].concat($$('a, button', menu));
        var i = f.indexOf(document.activeElement);
        if (e.shiftKey && i <= 0) { e.preventDefault(); f[f.length - 1].focus(); }
        else if (!e.shiftKey && i === f.length - 1) { e.preventDefault(); f[0].focus(); }
      }
    });
    $$('a', menu).forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });
    window.addEventListener('resize', function () { if (window.innerWidth >= 1024) setMenu(false); });
  }

  /* ---------- Split headlines into animated lines ---------- */
  $$('[data-split]').forEach(function (el) {
    var lines = el.innerHTML.split(/<br\s*\/?>/i);
    el.innerHTML = lines.map(function (l, i) { return '<span class="ln"><span style="--l:' + i + '">' + l.trim() + '</span></span>'; }).join('');
    el.classList.add('split');
  });

  /* ---------- Reveal on scroll ---------- */
  var revealEls = $$('[data-reveal], .split, .flute.draw');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    revealEls.forEach(function (el) { io.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add('in'); });
  }

  /* ---------- Hero depth (pointer) + parallax (scroll) ---------- */
  var stack = $('.stack');
  if (stack && finePointer && !reduce) {
    var hero = stack.closest('.hero');
    hero.addEventListener('pointermove', function (e) {
      var r = hero.getBoundingClientRect();
      var x = (e.clientX - r.left) / r.width - 0.5;
      var y = (e.clientY - r.top) / r.height - 0.5;
      stack.style.transform = 'rotateY(' + (x * 7).toFixed(2) + 'deg) rotateX(' + (-y * 5).toFixed(2) + 'deg)';
    });
    hero.addEventListener('pointerleave', function () { stack.style.transform = ''; });
  }
  var para = $$('[data-parallax]');
  if (para.length && !reduce) {
    var ticking = false;
    var update = function () {
      var vh = window.innerHeight;
      para.forEach(function (el) {
        var r = el.getBoundingClientRect();
        if (r.bottom < -100 || r.top > vh + 100) return;
        var p = (r.top + r.height / 2 - vh / 2) / vh; // -1..1 around centre
        var amt = parseFloat(el.getAttribute('data-parallax')) || 40;
        var img = el.querySelector('img');
        if (img) img.style.transform = 'translate3d(0,' + (p * -amt).toFixed(1) + 'px,0) scale(1.12)';
      });
      ticking = false;
    };
    window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
    window.addEventListener('resize', update);
    update();
  }

  /* ---------- Product index: image follows the cursor ---------- */
  var list = $('.index-list');
  var preview = $('.preview');
  if (list && preview && finePointer && !reduce) {
    var imgs = $$('img', preview);
    var px = 0, py = 0, cx = 0, cy = 0, raf = null;
    var loop = function () {
      cx += (px - cx) * 0.18; cy += (py - cy) * 0.18;
      preview.style.transform = 'translate3d(' + (cx + 28).toFixed(1) + 'px,' + (cy - 110).toFixed(1) + 'px,0)';
      raf = Math.abs(px - cx) + Math.abs(py - cy) > 0.5 ? requestAnimationFrame(loop) : null;
    };
    list.addEventListener('pointermove', function (e) { px = e.clientX; py = e.clientY; if (!raf) raf = requestAnimationFrame(loop); });
    $$('a', list).forEach(function (a, i) {
      a.addEventListener('pointerenter', function (e) {
        if (!preview.classList.contains('on')) { cx = px = e.clientX; cy = py = e.clientY; }
        preview.classList.add('on');
        imgs.forEach(function (im, j) { im.classList.toggle('on', i === j); });
      });
    });
    list.addEventListener('pointerleave', function () { preview.classList.remove('on'); });
  }

  /* ---------- Products sub-navigation: highlight current section ---------- */
  var subLinks = $$('.subnav a');
  if (subLinks.length && 'IntersectionObserver' in window) {
    var map = {};
    subLinks.forEach(function (a) { var id = a.getAttribute('href').slice(1); map[id] = a; });
    var sio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          subLinks.forEach(function (a) { a.classList.remove('on'); });
          var a = map[en.target.id];
          if (a) { a.classList.add('on'); if (a.scrollIntoView && a.parentNode.parentNode.scrollWidth > a.parentNode.parentNode.clientWidth) a.parentNode.parentNode.scrollTo({ left: a.offsetLeft - 16, behavior: 'smooth' }); }
        }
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

    // Product names grouped by category, for the second dropdown.
    var PRODUCTS = {
      'Paper grades': ['Kraftliner', 'Testliner', 'White Top Testliner', 'Fluting paper', 'Other paper grade'],
      'Packaging board and materials': ['Packaging board', 'Paperboard', 'Carton-making materials', 'Corrugated packaging materials', 'Other board grade'],
      'Agricultural commodities': ['Maize', 'Selected grains'],
      'Other / not sure': ['Not sure yet']
    };
    function fillProducts(selected) {
      var list = PRODUCTS[catSel.value] || [];
      prodSel.innerHTML = '<option value="">' + (list.length ? 'Select a product' : 'Choose category first') + '</option>' +
        list.map(function (p) { return '<option' + (p === selected ? ' selected' : '') + '>' + p + '</option>'; }).join('');
      prodSel.disabled = !list.length;
    }
    catSel.addEventListener('change', function () { fillProducts(); });

    // Prefill from links such as contact.html?product=Kraftliner#quote
    var params = new URLSearchParams(location.search);
    var want = params.get('product');
    if (want) {
      Object.keys(PRODUCTS).forEach(function (c) { if (PRODUCTS[c].indexOf(want) > -1) { catSel.value = c; } });
    }
    fillProducts(want);

    var rules = {
      name: function (v) { return v.length >= 2 || 'Please enter your full name.'; },
      company: function (v) { return v.length >= 2 || 'Please enter your company name.'; },
      email: function (v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v) || 'Please enter a valid email address, e.g. name@company.com.'; },
      phone: function (v) { return !v || /^[+()\d\s-]{7,20}$/.test(v) || 'Please enter a valid phone number, or leave it blank.'; },
      category: function (v) { return !!v || 'Please choose a product category.'; },
      product: function (v) { return !!v || 'Please choose a product.'; },
      quantity: function (v) { return v.length >= 1 || 'Please give an approximate quantity (e.g. 50 tonnes).'; },
      privacy: function (v, el) { return el.checked || 'Please confirm you have read the privacy policy.'; }
    };
    function check(el) {
      var rule = rules[el.name];
      if (!rule) return true;
      var v = (el.value || '').trim();
      var res = rule(v, el);
      var field = el.closest('.field') || el.closest('.consent');
      var err = document.getElementById(el.getAttribute('aria-describedby'));
      if (res === true) { field && field.classList.remove('invalid'); el.removeAttribute('aria-invalid'); if (err) err.textContent = ''; return true; }
      if (field) field.classList.add('invalid');
      el.setAttribute('aria-invalid', 'true');
      if (err) err.textContent = res;
      return false;
    }
    $$('input, select, textarea', form).forEach(function (el) {
      el.addEventListener('blur', function () { if (el.value || el.closest('.invalid')) check(el); });
      el.addEventListener('input', function () { if (el.closest('.invalid')) check(el); });
      el.addEventListener('change', function () { if (el.closest('.invalid')) check(el); });
    });

    function say(kind, html) {
      status.className = 'form-status show ' + kind;
      status.innerHTML = html;
      status.setAttribute('tabindex', '-1');
      status.focus({ preventScroll: false });
    }

    function summary(d) {
      return [
        'Request for quotation, via the Lonar website',
        '',
        'Name: ' + d.name,
        'Company: ' + d.company,
        'Email: ' + d.email,
        'Telephone: ' + (d.phone || '-'),
        'Category: ' + d.category,
        'Product: ' + d.product,
        'Specification: ' + (d.specification || '-'),
        'Quantity: ' + d.quantity,
        '',
        'Message:',
        d.message || '-'
      ].join('\n');
    }

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      status.className = 'form-status';
      var els = $$('input, select, textarea', form).filter(function (el) { return rules[el.name]; });
      var bad = els.filter(function (el) { return !check(el); });
      if (bad.length) { bad[0].focus(); return; }

      // Spam checks: hidden honeypot field and a minimum fill time.
      if (form.elements.website && form.elements.website.value) return;
      if (Date.now() - started < 3000) { say('bad', 'That was very quick. Please check your details and press send again.'); started = 0; return; }

      var d = {};
      ['name', 'company', 'email', 'phone', 'category', 'product', 'specification', 'quantity', 'message'].forEach(function (k) {
        d[k] = (form.elements[k] && form.elements[k].value || '').trim().slice(0, 4000);
      });

      if (!CONFIG.web3formsKey) {
        // No delivery service configured yet: hand over to the visitor's email app.
        var subject = 'Quote request: ' + d.product + ' (' + d.company + ')';
        var href = 'mailto:' + CONFIG.email + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(summary(d));
        say('info', '<strong>Your email app should now open</strong> with your enquiry written out to ' + CONFIG.email + '. Please press send there to deliver it. If nothing opened, email us directly at <a href="mailto:' + CONFIG.email + '">' + CONFIG.email + '</a>.');
        window.location.href = href;
        return;
      }

      form.classList.add('is-sending');
      btn.disabled = true;
      var payload = {
        access_key: CONFIG.web3formsKey,
        subject: 'Quote request: ' + d.product + ' (' + d.company + ')',
        from_name: 'Lonar website',
        replyto: d.email,
        botcheck: '',
        'Full name': d.name, 'Company': d.company, 'Email': d.email, 'Telephone': d.phone || '-',
        'Product category': d.category, 'Product': d.product, 'Specification': d.specification || '-',
        'Quantity': d.quantity, 'Message': d.message || '-'
      };
      var ctrl = 'AbortController' in window ? new AbortController() : null;
      var timer = setTimeout(function () { if (ctrl) ctrl.abort(); }, 20000);
      fetch('https://api.web3forms.com/submit', {
        method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify(payload), signal: ctrl ? ctrl.signal : undefined
      }).then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
        .then(function (res) {
          if (res.ok && res.j && res.j.success) {
            form.reset(); fillProducts();
            say('ok', '<strong>Thank you, your request has been sent.</strong> We will reply to ' + d.email.replace(/</g, '') + ' as soon as possible, usually within one working day.');
          } else {
            throw new Error((res.j && res.j.message) || 'Send failed');
          }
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
