/* Lonar Trading Company Limited: motion layer.
   Reading progress, section rail, cursor label, sliding nav indicator,
   magnetic buttons, hero glow and the scroll-scrubbed expanding image.
   Transform/opacity only, one requestAnimationFrame per frame, and
   everything switches off for "reduce motion". */
(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  var $ = function (s, el) { return (el || document).querySelector(s); };
  var $$ = function (s, el) { return Array.prototype.slice.call((el || document).querySelectorAll(s)); };
  var clamp = function (v, a, b) { return Math.max(a, Math.min(b, v)); };
  var fns = [], queued = false;
  var frame = function () { queued = false; fns.forEach(function (f) { f(); }); };
  var tick = function () { if (!queued) { queued = true; requestAnimationFrame(frame); } };
  window.addEventListener('scroll', tick, { passive: true });
  window.addEventListener('resize', tick);

  /* Reading progress */
  var bar = document.createElement('div');
  bar.className = 'progress'; bar.setAttribute('aria-hidden', 'true'); bar.innerHTML = '<i></i>';
  document.body.appendChild(bar);
  fns.push(function () {
    var max = document.documentElement.scrollHeight - window.innerHeight;
    bar.style.setProperty('--sp', max > 0 ? (window.scrollY / max).toFixed(4) : 0);
  });

  /* Section rail (home) */
  var rail = $('.rail');
  if (rail) {
    var links = $$('a', rail);
    var targets = links.map(function (a) { return document.getElementById(a.getAttribute('href').slice(1)); });
    var foot = $('.site-footer');
    fns.push(function () {
      var mid = window.innerHeight * 0.45, cur = -1;
      targets.forEach(function (t, i) { if (t && t.getBoundingClientRect().top < mid) cur = i; });
      if (cur !== rail._cur) { rail._cur = cur; links.forEach(function (a, i) { a.classList.toggle('on', i === cur); if (i === cur) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); }); }
      rail.classList.toggle('off', window.scrollY < window.innerHeight * 0.6 || (foot && foot.getBoundingClientRect().top < window.innerHeight * 0.7));
    });
  }

  /* Cursor label over selected elements (the normal pointer stays visible) */
  if (fine && !reduce) {
    var cur = document.createElement('div');
    cur.className = 'cursor'; cur.setAttribute('aria-hidden', 'true');
    document.body.appendChild(cur);
    var x = 0, y = 0, cx = 0, cy = 0, run = false;
    var loop = function () {
      cx += (x - cx) * 0.2; cy += (y - cy) * 0.2;
      cur.style.transform = 'translate3d(' + cx.toFixed(1) + 'px,' + cy.toFixed(1) + 'px,0)';
      run = Math.abs(x - cx) + Math.abs(y - cy) > 0.3;
      if (run) requestAnimationFrame(loop);
    };
    window.addEventListener('pointermove', function (e) { x = e.clientX; y = e.clientY; if (!run) { run = true; requestAnimationFrame(loop); } }, { passive: true });
    $$('[data-cursor]').forEach(function (el) {
      el.addEventListener('pointerenter', function (e) { cur.textContent = el.getAttribute('data-cursor'); cx = x = e.clientX; cy = y = e.clientY; loop(); cur.classList.add('on'); });
      el.addEventListener('pointerleave', function () { cur.classList.remove('on'); });
    });
  }

  /* Sliding nav indicator */
  var nav = $('.nav');
  if (nav && fine) {
    var ind = document.createElement('span');
    ind.className = 'nav-ind'; ind.setAttribute('aria-hidden', 'true');
    nav.appendChild(ind);
    var current = $('a.top[aria-current="page"]', nav);
    var place = function (a) {
      if (!a) { ind.style.opacity = 0; return; }
      var n = nav.getBoundingClientRect(), r = a.getBoundingClientRect();
      ind.style.width = (r.width - (a.querySelector('svg') ? 16 : 0)) + 'px';
      ind.style.transform = 'translateX(' + (r.left - n.left) + 'px)';
      ind.style.opacity = 1;
    };
    $$('a.top', nav).forEach(function (a) {
      a.addEventListener('pointerenter', function () { place(a); });
      a.addEventListener('focus', function () { place(a); });
    });
    nav.addEventListener('pointerleave', function () { place(current); });
    window.addEventListener('resize', function () { place(current); });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { place(current); }); else place(current);
  }

  /* Magnetic buttons */
  if (fine && !reduce) {
    $$('[data-magnetic]').forEach(function (el) {
      var k = parseFloat(el.getAttribute('data-magnetic')) || 0.3;
      el.addEventListener('pointermove', function (e) {
        var r = el.getBoundingClientRect();
        el.style.translate = ((e.clientX - r.left - r.width / 2) * k).toFixed(1) + 'px ' + ((e.clientY - r.top - r.height / 2) * k).toFixed(1) + 'px';
      });
      el.addEventListener('pointerleave', function () { el.style.translate = '0 0'; });
    });
  }

  /* Hero glow follows the pointer */
  var hero = $('.hero');
  if (hero && fine && !reduce) {
    var glow = $('.hero-glow', hero), gq = false, gx = 0, gy = 0;
    hero.addEventListener('pointermove', function (e) {
      gx = e.clientX; gy = e.clientY + window.scrollY - hero.offsetTop;
      if (glow && !gq) { gq = true; requestAnimationFrame(function () { gq = false; glow.style.setProperty('--gx', gx + 'px'); glow.style.setProperty('--gy', gy + 'px'); }); }
    }, { passive: true });
  }

  /* Hero content drifts up and fades as the visitor scrolls away */
  var heroIn = $('.hero-in');
  if (heroIn && !reduce) {
    var lastH = -1;
    fns.push(function () {
      var y = window.scrollY, vh = window.innerHeight;
      if (y > vh * 1.2 && lastH === 1) return;
      var k = clamp(y / vh, 0, 1);
      heroIn.style.setProperty('--hy', (k * 90).toFixed(1) + 'px');
      heroIn.style.setProperty('--ho', (1 - k * 1.1).toFixed(3));
      lastH = k >= 1 ? 1 : 0;
    });
  }

  /* Expanding image, scrubbed by scroll position */
  $$('.expand').forEach(function (sec) {
    if (reduce) { sec.style.setProperty('--e', 0); return; }
    var lastE = -1;
    fns.push(function () {
      if (window.innerWidth < 1024) { if (lastE !== 0) { sec.style.setProperty('--e', 0); lastE = 0; } return; }
      var r = sec.getBoundingClientRect(), vh = window.innerHeight;
      if (r.bottom < 0 || r.top > vh) return;
      var e = +(1 - clamp((-r.top / (r.height - vh)) / 0.75, 0, 1)).toFixed(3);
      if (e !== lastE) { sec.style.setProperty('--e', e); lastE = e; }
    });
  });

  tick();
})();
