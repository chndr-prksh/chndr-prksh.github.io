(function () {
  'use strict';
  var root = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  document.getElementById('year').textContent = new Date().getFullYear();

  /* Theme toggle */
  var themeBtn = document.getElementById('themeToggle');
  function currentTheme() {
    return root.dataset.theme || (matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark');
  }
  themeBtn.addEventListener('click', function () {
    var next = currentTheme() === 'dark' ? 'light' : 'dark';
    root.dataset.theme = next;
    localStorage.setItem('theme', next);
  });

  /* Nav: scrolled state + mobile menu */
  var nav = document.getElementById('nav');
  var menuBtn = document.getElementById('menuBtn');
  var links = document.getElementById('navLinks');
  function onScroll() { nav.classList.toggle('is-scrolled', window.scrollY > 12); }
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  function setMenu(open) {
    menuBtn.setAttribute('aria-expanded', String(open));
    menuBtn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    links.classList.toggle('is-open', open);
    nav.classList.toggle('menu-open', open);
  }
  menuBtn.addEventListener('click', function () { setMenu(menuBtn.getAttribute('aria-expanded') !== 'true'); });
  links.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setMenu(false); });
  document.addEventListener('click', function (e) { if (!nav.contains(e.target)) setMenu(false); });

  /* Active section highlight */
  var navAnchors = Array.prototype.slice.call(links.querySelectorAll('a'));
  var sections = navAnchors.map(function (a) { return document.querySelector(a.getAttribute('href')); });
  if ('IntersectionObserver' in window) {
    var secObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          navAnchors.forEach(function (a) { a.classList.toggle('is-current', a.getAttribute('href') === '#' + en.target.id); });
        }
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    sections.forEach(function (s) { if (s) secObs.observe(s); });
  }

  /* Reveal on scroll */
  var reveals = document.querySelectorAll('.reveal');
  if (reduce || !('IntersectionObserver' in window)) {
    reveals.forEach(function (el) { el.classList.add('is-in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          var el = en.target;
          var siblings = el.parentElement ? Array.prototype.indexOf.call(el.parentElement.children, el) : 0;
          el.style.transitionDelay = Math.min(siblings, 6) * 60 + 'ms';
          el.classList.add('is-in');
          io.unobserve(el);
        }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    reveals.forEach(function (el) { io.observe(el); });
  }

  /* Count-up stats */
  var counters = document.querySelectorAll('[data-count]');
  function runCount(el) {
    var end = parseFloat(el.dataset.count);
    var pre = el.dataset.prefix || '';
    var suf = el.dataset.suffix || '';
    if (reduce) { el.textContent = pre + end + suf; return; }
    var t0 = null, dur = 1400;
    function step(t) {
      if (!t0) t0 = t;
      var p = Math.min((t - t0) / dur, 1);
      var eased = 1 - Math.pow(1 - p, 3);
      el.textContent = pre + Math.round(end * eased) + suf;
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  if ('IntersectionObserver' in window) {
    var cObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { runCount(en.target); cObs.unobserve(en.target); } });
    }, { threshold: 0.6 });
    counters.forEach(function (c) { cObs.observe(c); });
  }

  /* Project filters */
  var chips = document.querySelectorAll('.chip');
  var cards = document.querySelectorAll('#projects .card');
  chips.forEach(function (chip) {
    chip.addEventListener('click', function () {
      var f = chip.dataset.filter;
      chips.forEach(function (c) {
        var on = c === chip;
        c.classList.toggle('is-active', on);
        c.setAttribute('aria-selected', String(on));
      });
      cards.forEach(function (card) {
        var show = f === 'all' || card.dataset.cat === f;
        card.classList.toggle('is-hidden', !show);
        if (show) card.classList.add('is-in');
      });
    });
  });

  /* Card cursor glow */
  cards.forEach(function (card) {
    card.addEventListener('pointermove', function (e) {
      var r = card.getBoundingClientRect();
      card.style.setProperty('--mx', (e.clientX - r.left) + 'px');
      card.style.setProperty('--my', (e.clientY - r.top) + 'px');
    });
  });

  /* Hero console: cycles through demo runs of my own tools */
  var body = document.getElementById('consoleBody');
  if (body) {
    var RUNS = [
      {
        lines: [
          ['cmd', 'shipgate run answer-quality --bar quality.yaml'],
          ['dim', 'loading golden set + human-calibrated judge…'],
          ['row', 'answer acceptance', '84%', '≥ 80%'],
          ['row', 'agent task completion', '>80%', '≥ 80%'],
          ['row', 'critical incidents', '0', '= 0'],
          ['row', 'regression vs. main', 'none', 'none']
        ],
        verdict: 'GO · exit 0',
        note: 'Define "good" before you ship.'
      },
      {
        lines: [
          ['cmd', 'facet audit chndr-prksh.github.io --devices all'],
          ['dim', 'rendering on 290+ phones, tablets, desktops…'],
          ['row', 'horizontal overflow', '0', '= 0'],
          ['row', 'tap targets', 'pass', 'pass'],
          ['row', 'text clipping', '0', '= 0'],
          ['row', 'light + dark', 'pass', 'pass']
        ],
        verdict: 'PASS',
        note: 'One page, every screen. CLI + MCP for agents.'
      },
      {
        lines: [
          ['cmd', 'ledgerline signals --markets US,NSE'],
          ['dim', 'free EOD data · open, rule-based method'],
          ['row', 'universe', 'liquid US + NSE', ''],
          ['row', 'signals', 'buy · exit · sell', ''],
          ['row', 'backtest', 'published', ''],
          ['row', 'signal log', 'append-only', '']
        ],
        verdict: 'PUBLISHED',
        note: 'Signals on the record. Not financial advice.'
      }
    ];
    var tabs = document.querySelectorAll('.console__tabs button');
    var verdict = document.getElementById('verdict');
    var note = document.getElementById('consoleNote');
    var bar = document.getElementById('consoleProgress');
    var timers = [], cur = 0, visible = true, HOLD = 3600;

    function esc(t) { return t.replace(/&/g, '&amp;').replace(/</g, '&lt;'); }
    function pad(t, n) { while (t.length < n) t += ' '; return t; }
    function lineHtml(l) {
      if (l[0] === 'row') {
        var mark = l[3] ? '<span class="ok">✓</span> <span class="dim">' + esc(l[3]) + '</span>' : '<span class="ok">✓</span>';
        return '<span class="ln">' + esc(pad(l[1], 22)) + '<span class="val">' + esc(pad(l[2], 8)) + '</span> ' + mark + '</span>';
      }
      return '<span class="ln ' + l[0] + '">' + esc(l[1]) + '</span>';
    }
    function clear() { timers.forEach(clearTimeout); timers = []; }
    function later(fn, ms) { timers.push(setTimeout(fn, ms)); }
    function setTab(i) {
      tabs.forEach(function (t, j) {
        t.classList.toggle('is-active', i === j);
        t.setAttribute('aria-selected', String(i === j));
      });
    }
    function show(i, animate) {
      clear(); cur = i; setTab(i);
      var run = RUNS[i];
      note.textContent = run.note;
      verdict.classList.remove('is-go'); verdict.textContent = 'running…';
      bar.style.transition = 'none'; bar.style.width = '0';
      if (!animate) {
        body.innerHTML = run.lines.map(lineHtml).join('');
        verdict.textContent = run.verdict; verdict.classList.add('is-go');
        return;
      }
      var cmd = run.lines[0][1], html = '', k = 0;
      body.innerHTML = '<span class="ln cmd"></span>';
      var cmdEl = body.firstChild;
      (function type() {
        if (k <= cmd.length) {
          cmdEl.innerHTML = esc(cmd.slice(0, k)) + '<span class="caret"></span>';
          k++; later(type, 22 + Math.random() * 30);
          return;
        }
        cmdEl.textContent = cmd;
        html = body.innerHTML;
        run.lines.slice(1).forEach(function (l, n) {
          later(function () { html += lineHtml(l); body.innerHTML = html + '<span class="caret"></span>'; }, 300 + n * 380);
        });
        var done = 300 + (run.lines.length - 1) * 380 + 250;
        later(function () {
          body.innerHTML = html;
          verdict.textContent = run.verdict; verdict.classList.add('is-go');
          requestAnimationFrame(function () {
            bar.style.transition = 'width ' + HOLD + 'ms linear'; bar.style.width = '100%';
          });
        }, done);
        later(function () { if (visible) show((cur + 1) % RUNS.length, true); }, done + HOLD);
      })();
    }
    tabs.forEach(function (t, i) { t.addEventListener('click', function () { show(i, !reduce); }); });
    if (reduce || !('IntersectionObserver' in window)) show(0, false);
    else {
      show(0, true);
      new IntersectionObserver(function (en) {
        var was = visible; visible = en[0].isIntersecting;
        if (visible && !was) show(cur, true);
        if (!visible) clear();
      }).observe(body);
    }
  }


  /* Hero deck: cycles featured case studies */
  var deck = document.querySelector('.deck');
  if (deck) {
    var deckCards = deck.querySelectorAll('.dk'), deckDots = deck.querySelectorAll('.deck__dots button'), deckI = 0, deckT = null, n = deckCards.length;
    function place(i) {
      deckI = (i + n) % n;
      deckCards.forEach(function (c, j) {
        var pos = (j - deckI + n) % n;
        c.dataset.pos = pos > 2 ? 'x' : pos;
        c.tabIndex = pos === 0 ? 0 : -1;
        c.setAttribute('aria-hidden', String(pos !== 0));
      });
      deckDots.forEach(function (d, j) { d.classList.toggle('on', j === deckI); d.setAttribute('aria-selected', String(j === deckI)); });
    }
    function start() { if (!reduce && !deckT) deckT = setInterval(function () { place(deckI + 1); }, 4200); }
    function halt() { clearInterval(deckT); deckT = null; }
    deckDots.forEach(function (d, j) { d.addEventListener('click', function () { halt(); place(j); }); });
    deck.addEventListener('mouseenter', halt);
    deck.addEventListener('mouseleave', start);
    deck.addEventListener('focusin', halt);
    place(0); start();
  }

  /* murmur card: drifting crowd of dots that "react" in waves */
  var canvas = document.querySelector('.v-murmur canvas');
  if (canvas && canvas.getContext) {
    var ctx = canvas.getContext('2d');
    var dots = [], W = 0, H = 0, dpr = Math.min(window.devicePixelRatio || 1, 2), running = false, raf;
    function size() {
      var r = canvas.getBoundingClientRect();
      W = r.width; H = r.height;
      canvas.width = W * dpr; canvas.height = H * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      var n = Math.round((W * H) / 380);
      dots = [];
      for (var i = 0; i < n; i++) dots.push({ x: Math.random() * W, y: Math.random() * H, p: Math.random() * Math.PI * 2 });
    }
    function colors() {
      var cs = getComputedStyle(root);
      return [cs.getPropertyValue('--accent').trim(), cs.getPropertyValue('--accent-2').trim(), cs.getPropertyValue('--faint').trim()];
    }
    function draw(t) {
      var c = colors();
      ctx.clearRect(0, 0, W, H);
      var wave = (t / 2600) % 1.6 - 0.3;
      for (var i = 0; i < dots.length; i++) {
        var d = dots[i];
        var dx = d.x / W - wave;
        var hit = Math.exp(-dx * dx * 60);
        var y = d.y + Math.sin(t / 900 + d.p) * 2;
        ctx.globalAlpha = 0.35 + hit * 0.65;
        ctx.fillStyle = hit > 0.5 ? (d.p > Math.PI ? c[0] : c[1]) : c[2];
        ctx.beginPath();
        ctx.arc(d.x, y - hit * 6, 1.3 + hit * 1.2, 0, Math.PI * 2);
        ctx.fill();
      }
      ctx.globalAlpha = 1;
      if (running) raf = requestAnimationFrame(draw);
    }
    size();
    window.addEventListener('resize', function () { size(); if (!running) draw(0); });
    if (reduce || !('IntersectionObserver' in window)) { draw(1200); }
    else {
      new IntersectionObserver(function (entries) {
        running = entries[0].isIntersecting;
        if (running) raf = requestAnimationFrame(draw); else cancelAnimationFrame(raf);
      }).observe(canvas);
    }
  }
})();
