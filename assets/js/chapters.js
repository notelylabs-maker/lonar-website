/* Chapter home: loader, colour worlds, chapter reveals. IntersectionObserver only, no scroll math. */
(function () {
  'use strict';
  var root = document.documentElement, body = document.body;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var worlds = document.querySelector('.worlds');
  if (!worlds) return;
  body.classList.add('has-worlds');
  var layers = {};
  Array.prototype.forEach.call(worlds.children, function (l) { layers[l.getAttribute('data-w')] = l; });
  var cur = null;
  function setWorld(w) { if (w === cur || !layers[w]) return; if (cur) layers[cur].classList.remove('on'); layers[w].classList.add('on'); cur = w; }
  setWorld('navy');
  var secs = document.querySelectorAll('main > [data-world]');
  if ('IntersectionObserver' in window) {
    var wio = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) setWorld(e.target.getAttribute('data-world')); }); }, { rootMargin: '-45% 0px -45% 0px' });
    secs.forEach(function (s) { wio.observe(s); });
    var cio = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); cio.unobserve(e.target); } }); }, { rootMargin: '0px 0px -15% 0px' });
    document.querySelectorAll('.ch, .flow-row').forEach(function (c) { cio.observe(c); });
  } else { document.querySelectorAll('.ch, .flow-row').forEach(function (c) { c.classList.add('in'); }); }

  /* Loader: counts to 100 (max ~1.1s), first visit per session only */
  var loader = document.querySelector('.loader');
  if (loader && !root.classList.contains('seen') && !reduce) {
    var n = loader.querySelector('.loader-n'), t0 = performance.now();
    (function tick(now) { var p = Math.min(1, (now - t0) / 1000); n.textContent = Math.round(p * 100); if (p < 1) requestAnimationFrame(tick); else setTimeout(function () { root.classList.add('loaded'); }, 120); })(t0);
    try { sessionStorage.setItem('lonar-intro', '1'); } catch (e) {}
  } else if (loader) { root.classList.add('loaded'); }
})();

/* Hero depth on pointer + reels spin with scroll (transform only, measured once) */
(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  var stage = document.querySelector('.stage');
  if (stage && fine && !reduce) {
    var layers = Array.prototype.slice.call(stage.querySelectorAll('[data-depth]'));
    var q = false, mx = 0, my = 0;
    stage.addEventListener('pointermove', function (e) {
      mx = e.clientX / window.innerWidth - .5; my = e.clientY / window.innerHeight - .5;
      if (!q) { q = true; requestAnimationFrame(function () { q = false; layers.forEach(function (l) { var d = +l.getAttribute('data-depth'); l.style.transform = 'translate3d(' + (mx * -40 * d).toFixed(1) + 'px,' + (my * -26 * d).toFixed(1) + 'px,0)'; }); }); }
    }, { passive: true });
  }
  if (reduce) return;
  var spins = Array.prototype.slice.call(document.querySelectorAll('.spin, .spin-flat'));
  var sq = false;
  window.addEventListener('scroll', function () {
    if (sq) return; sq = true;
    requestAnimationFrame(function () { sq = false; var a = (window.scrollY * 0.12).toFixed(1); spins.forEach(function (g) { g.style.transform = 'rotate(' + a + 'deg)'; }); });
  }, { passive: true });
})();
