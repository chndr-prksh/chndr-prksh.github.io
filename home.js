(function () {
  'use strict';
  try { localStorage.removeItem('theme'); } catch (e) {}
  var y = document.getElementById('year'); if (y) y.textContent = new Date().getFullYear();
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* mobile menu */
  var menu = document.getElementById('menuBtn'), links = document.getElementById('navLinks');
  function setMenu(o) { menu.setAttribute('aria-expanded', String(o)); links.classList.toggle('open', o); }
  menu.addEventListener('click', function () { setMenu(menu.getAttribute('aria-expanded') !== 'true'); });
  links.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setMenu(false); });

  /* active nav link */
  var navA = Array.prototype.slice.call(links.querySelectorAll('a[href^="#"]'));
  if ('IntersectionObserver' in window) {
    var so = new IntersectionObserver(function (es) { es.forEach(function (en) { if (en.isIntersecting) navA.forEach(function (a) { a.classList.toggle('is-current', a.getAttribute('href') === '#' + en.target.id); }); }); }, { rootMargin: '-45% 0px -50% 0px' });
    navA.forEach(function (a) { var s = document.querySelector(a.getAttribute('href')); if (s) so.observe(s); });
  }

  /* reveal */
  var rv = document.querySelectorAll('.reveal');
  if (reduce || !('IntersectionObserver' in window)) rv.forEach(function (el) { el.classList.add('visible'); });
  else {
    var io = new IntersectionObserver(function (es) { es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('visible'); io.unobserve(en.target); } }); }, { threshold: .08, rootMargin: '0px 0px -30px 0px' });
    rv.forEach(function (el) { io.observe(el); });
  }

  /* about toggle */
  var at = document.getElementById('aboutToggle'), ab = document.getElementById('about');
  at.addEventListener('click', function () {
    var open = at.getAttribute('aria-expanded') !== 'true';
    at.setAttribute('aria-expanded', String(open)); ab.hidden = !open;
    at.textContent = open ? 'A little less about me' : 'A little about me';
  });

  /* work filters */
  var fs = document.querySelectorAll('.filter'), tiles = document.querySelectorAll('#workGrid .tile');
  fs.forEach(function (b) {
    b.addEventListener('click', function () {
      var f = b.dataset.filter;
      fs.forEach(function (x) { x.classList.toggle('is-active', x === b); x.setAttribute('aria-pressed', String(x === b)); });
      tiles.forEach(function (t) { var show = f === 'all' || t.dataset.cat === f; t.classList.toggle('is-hidden', !show); if (show) t.classList.add('visible'); });
      fit();
    });
  });

  /* cursor glow on tiles */
  document.querySelectorAll('.tile').forEach(function (t) {
    t.addEventListener('pointermove', function (e) { var r = t.getBoundingClientRect(); t.style.setProperty('--mx', (e.clientX - r.left) + 'px'); t.style.setProperty('--my', (e.clientY - r.top) + 'px'); });
  });

  /* hero deck: cycles featured case studies */
  var deck = document.querySelector('.deck');
  if (deck) {
    var cards = deck.querySelectorAll('.dk'), dots = deck.querySelectorAll('.deck__dots button'), di = 0, dt = null, n = cards.length;
    function place(i) {
      di = (i + n) % n;
      cards.forEach(function (c, j) { var p = (j - di + n) % n; c.dataset.pos = p > 2 ? 'x' : p; c.tabIndex = p === 0 ? 0 : -1; c.setAttribute('aria-hidden', String(p !== 0)); });
      dots.forEach(function (d, j) { d.classList.toggle('on', j === di); });
    }
    function start() { if (!reduce && !dt) dt = setInterval(function () { place(di + 1); }, 4200); }
    function halt() { clearInterval(dt); dt = null; }
    dots.forEach(function (d, j) { d.addEventListener('click', function () { halt(); place(j); }); });
    deck.addEventListener('mouseenter', halt); deck.addEventListener('mouseleave', start); deck.addEventListener('focusin', halt);
    place(0); start();
  }

  /* scale product screens inside tile art */
  function fit() {
    document.querySelectorAll('.art .stage').forEach(function (s) {
      var w = s.parentElement.clientWidth; s.style.setProperty('--k', (w / 1100 * .92).toFixed(3));
    });
  }
  fit(); addEventListener('resize', fit); addEventListener('load', fit);
})();
