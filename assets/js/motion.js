/* Lonar Trading Company Limited: scroll engine + motion layer.

   Performance rules (why this file looks the way it does):
   - Element positions are MEASURED ONCE (on load, resize and when the page
     height changes) and cached. While scrolling we only read window.scrollY,
     so no frame ever forces the browser to recalculate layout.
   - Everything that moves uses transform or opacity, which the GPU composites.
   - One requestAnimationFrame per frame, and only while the page is scrolling.
   - Off for visitors who prefer reduced motion. */
(function () {
  'use strict';
  var root = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  var $ = function (s, el) { return (el || document).querySelector(s); };
  var $$ = function (s, el) { return Array.prototype.slice.call((el || document).querySelectorAll(s)); };
  var clamp = function (v, a, b) { return Math.max(a, Math.min(b, v)); };

  /* ---------------- Engine ---------------- */
  var measures = [], updates = [], vh = window.innerHeight, vw = window.innerWidth, docH = 0, queued = false, lastY = -1;
  function pageTop(el) { var r = el.getBoundingClientRect(); return r.top + window.scrollY; }
  function measure() {
    vh = window.innerHeight; vw = window.innerWidth;
    docH = document.documentElement.scrollHeight;
    measures.forEach(function (m) { m(); });
    lastY = -1; frame();
  }
  function frame() {
    queued = false;
    var y = window.scrollY;
    if (y === lastY) return;
    var vel = lastY < 0 ? 0 : y - lastY;
    lastY = y;
    for (var i = 0; i < updates.length; i++) updates[i](y, vel);
  }
  function request() { if (!queued) { queued = true; requestAnimationFrame(frame); } }
  window.addEventListener('scroll', request, { passive: true });
  var rt; window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(measure, 120); });
  window.addEventListener('load', measure);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(measure);
  if ('ResizeObserver' in window) { var rh = 0, ro = new ResizeObserver(function () { var h = document.body.offsetHeight; if (Math.abs(h - rh) > 2) { rh = h; clearTimeout(rt); rt = setTimeout(measure, 150); } }); ro.observe(document.body); }
  window.LonarScroll = { measure: function (f) { measures.push(f); }, update: function (f) { updates.push(f); }, pageTop: pageTop, vh: function () { return vh; }, vw: function () { return vw; }, refresh: measure };

  /* ---------------- Reading progress ---------------- */
  var bar = document.createElement('div');
  bar.className = 'progress'; bar.setAttribute('aria-hidden', 'true'); bar.innerHTML = '<i></i>';
  document.body.appendChild(bar);
  var barI = bar.firstChild;
  updates.push(function (y) { var max = docH - vh; barI.style.transform = 'scaleX(' + (max > 0 ? clamp(y / max, 0, 1) : 0).toFixed(4) + ')'; });

  /* ---------------- Parallax ---------------- */
  var para = $$('[data-parallax]').map(function (el) { return { el: el, img: el.querySelector('img'), amt: parseFloat(el.getAttribute('data-parallax')) || 40, top: 0, h: 0 }; });
  if (para.length && !reduce) {
    measures.push(function () { para.forEach(function (p) { p.top = pageTop(p.el); p.h = p.el.offsetHeight; }); });
    updates.push(function (y) {
      if (vw < 900) return;
      para.forEach(function (p) {
        if (!p.img) return;
        var top = p.top - y;
        if (top + p.h < -150 || top > vh + 150) return;
        var k = (top + p.h / 2 - vh / 2) / vh;
        p.img.style.transform = 'translate3d(0,' + (k * -p.amt).toFixed(1) + 'px,0) scale(1.12)';
      });
    });
  }

  /* ---------------- Section rail (home) ---------------- */
  var rail = $('.rail');
  if (rail) {
    var links = $$('a', rail), tops = [], footTop = 1e9, cur = -2, off = null;
    var foot = $('.site-footer');
    measures.push(function () {
      tops = links.map(function (a) { var t = document.getElementById(a.getAttribute('href').slice(1)); return t ? pageTop(t) : 1e9; });
      footTop = foot ? pageTop(foot) : 1e9;
    });
    updates.push(function (y) {
      var mid = y + vh * 0.45, c = -1;
      tops.forEach(function (t, i) { if (t < mid) c = i; });
      if (c !== cur) { cur = c; links.forEach(function (a, i) { a.classList.toggle('on', i === c); if (i === c) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); }); }
      var o = y < vh * 0.6 || footTop - y < vh * 0.7;
      if (o !== off) { off = o; rail.classList.toggle('off', o); }
    });
  }

  /* ---------------- Hero content drifts away; marquee leans with scroll speed ---------------- */
  var heroIn = $('.hero-in');
  if (heroIn && !reduce) {
    updates.push(function (y) {
      if (y > vh * 1.3) return;
      var k = clamp(y / vh, 0, 1);
      heroIn.style.transform = 'translate3d(0,' + (k * 90).toFixed(1) + 'px,0)';
      heroIn.style.opacity = (1 - k * 1.1).toFixed(3);
    });
  }
  var mq = $('.marquee'), mqTop = 0, skew = 0, mqT = null;
  if (mq && !reduce) {
    var inner = $('.marquee-skew', mq);
    measures.push(function () { mqTop = pageTop(mq); });
    updates.push(function (y, vel) {
      if (!inner || mqTop - y > vh || mqTop - y < -200) return;
      skew = clamp(vel * -0.18, -8, 8);
      inner.style.transform = 'skewX(' + skew.toFixed(2) + 'deg)';
      clearTimeout(mqT); mqT = setTimeout(function () { inner.style.transform = 'skewX(0deg)'; }, 120);
    });
  }

  /* ---------------- Expanding image (pinned on desktop only) ---------------- */
  $$('.expand').forEach(function (sec) {
    var media = $('.expand-media', sec), shade = $('.expand-shade', sec), cap = $('.expand-cap', sec);
    var txt = $$('.expand-text .k, .expand-text h2 > span', sec);
    var top = 0, h = 0, last = -1;
    if (reduce) return;
    measures.push(function () { top = pageTop(sec); h = sec.offsetHeight; last = -1; });
    updates.push(function (y) {
      var pinned = vw >= 1024 && !root.classList.contains('still');
      var e = 0;
      if (pinned) {
        var r = top - y;
        if (r + h < 0 || r > vh) return;
        e = +(1 - clamp((-r / (h - vh)) / 0.75, 0, 1)).toFixed(3);
      }
      if (e === last) return; last = e;
      media.style.transform = pinned ? 'scale(' + (0.46 + (1 - e) * 0.54).toFixed(4) + ')' : '';
      if (shade) shade.style.opacity = pinned ? (0.65 + (1 - e) * 0.35).toFixed(3) : '';
      if (cap) cap.style.opacity = pinned ? clamp(e * 2 - 1, 0, 1).toFixed(3) : '0';
      txt.forEach(function (t, i) {
        t.style.opacity = pinned ? clamp(1 - e * 1.8, 0, 1).toFixed(3) : '';
        var dir = i === 1 ? -1 : i === 2 ? 1 : 0;
        t.style.transform = pinned && dir ? 'translate3d(' + (dir * e * 10).toFixed(2) + 'vw,0,0)' : '';
      });
    });
  });

  /* ---------------- Cursor label: only over marked images and titles ---------------- */
  if (fine && !reduce) {
    var cursor = document.createElement('div');
    cursor.className = 'cursor'; cursor.setAttribute('aria-hidden', 'true');
    document.body.appendChild(cursor);
    var x = 0, yy = 0, cx = 0, cy = 0, run = false, shown = false;
    var loop = function () {
      cx += (x - cx) * 0.24; cy += (yy - cy) * 0.24;
      cursor.style.transform = 'translate3d(' + cx.toFixed(1) + 'px,' + cy.toFixed(1) + 'px,0)';
      run = shown && (Math.abs(x - cx) + Math.abs(yy - cy) > 0.3);
      if (run) requestAnimationFrame(loop);
    };
    window.addEventListener('pointermove', function (e) { x = e.clientX; yy = e.clientY; if (shown && !run) { run = true; requestAnimationFrame(loop); } }, { passive: true });
    $$('[data-cursor]').forEach(function (el) {
      el.addEventListener('pointerenter', function (e) {
        cursor.textContent = el.getAttribute('data-cursor');
        if (!shown) { cx = x = e.clientX; cy = yy = e.clientY; }
        shown = true; cursor.classList.add('on'); if (!run) { run = true; requestAnimationFrame(loop); }
      });
      el.addEventListener('pointerleave', function () { shown = false; cursor.classList.remove('on'); });
    });
  }

  /* ---------------- Sliding nav indicator ---------------- */
  var nav = $('.nav');
  if (nav && fine) {
    var ind = document.createElement('span');
    ind.className = 'nav-ind'; ind.setAttribute('aria-hidden', 'true');
    nav.appendChild(ind);
    var navLinks = $$('a.top', nav), current = navLinks.indexOf($('a.top[aria-current="page"]', nav)), boxes = [];
    var place = function (i) {
      if (i < 0 || !boxes[i]) { ind.style.opacity = 0; return; }
      ind.style.width = boxes[i].w + 'px';
      ind.style.transform = 'translateX(' + boxes[i].x + 'px)';
      ind.style.opacity = 1;
    };
    measures.push(function () {
      var n = nav.getBoundingClientRect();
      boxes = navLinks.map(function (a) { var r = a.getBoundingClientRect(); return { x: r.left - n.left, w: r.width - (a.querySelector('svg') ? 16 : 0) }; });
      place(current);
    });
    navLinks.forEach(function (a, i) {
      a.addEventListener('pointerenter', function () { place(i); });
      a.addEventListener('focus', function () { place(i); });
    });
    nav.addEventListener('pointerleave', function () { place(current); });
  }

  /* ---------------- Magnetic buttons (box measured on enter, not every move) ---------------- */
  if (fine && !reduce) {
    $$('[data-magnetic]').forEach(function (el) {
      var k = parseFloat(el.getAttribute('data-magnetic')) || 0.3, box = null;
      el.addEventListener('pointerenter', function () { box = el.getBoundingClientRect(); });
      el.addEventListener('pointermove', function (e) {
        if (!box) return;
        el.style.translate = ((e.clientX - box.left - box.width / 2) * k).toFixed(1) + 'px ' + ((e.clientY - box.top - box.height / 2) * k).toFixed(1) + 'px';
      });
      el.addEventListener('pointerleave', function () { el.style.translate = '0 0'; box = null; });
    });
  }

  /* ---------------- Hero glow follows the pointer ---------------- */
  var hero = $('.hero');
  if (hero && fine && !reduce) {
    var glow = $('.hero-glow', hero), gq = false, gx = 0, gy = 0;
    hero.addEventListener('pointermove', function (e) {
      gx = e.clientX; gy = e.clientY + window.scrollY;
      if (glow && !gq) { gq = true; requestAnimationFrame(function () { gq = false; glow.style.transform = 'translate3d(' + gx + 'px,' + gy + 'px,0)'; }); }
    }, { passive: true });
  }

  measure();
})();
