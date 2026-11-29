(function () {
  'use strict';
  var root = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();

  /* Theme */
  var themeBtn = document.getElementById('themeToggle');
  themeBtn.addEventListener('click', function () {
    var cur = root.dataset.theme || (matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark');
    var next = cur === 'dark' ? 'light' : 'dark';
    root.dataset.theme = next;
    localStorage.setItem('theme', next);
  });

  /* Nav + mobile menu */
  var nav = document.getElementById('nav');
  var menuBtn = document.getElementById('menuBtn');
  var links = document.getElementById('navLinks');
  var bar = document.querySelector('.progress span');
  function onScroll() {
    nav.classList.toggle('is-scrolled', window.scrollY > 12);
    if (bar) {
      var h = document.documentElement.scrollHeight - window.innerHeight;
      bar.style.width = (h > 0 ? Math.min(window.scrollY / h, 1) * 100 : 0) + '%';
    }
  }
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

  /* Reveal */
  var reveals = document.querySelectorAll('.reveal');
  if (reduce || !('IntersectionObserver' in window)) {
    reveals.forEach(function (el) { el.classList.add('is-in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
      });
    }, { threshold: 0.08, rootMargin: '0px 0px -30px 0px' });
    reveals.forEach(function (el) { io.observe(el); });
  }


  /* ---------- Product screens: shared interactions ---------- */
  var SOURCES = {
    'D-0303': ['Site diary · 03 Mar', 'Steel for L3 not delivered. TC-02 stood down 6 h. Erectors re-deployed to L2 snagging.'],
    'CH-118': ['Site chat · 04 Mar 08:12', '“Supplier says new date is the 11th.”'],
    'ISS-214': ['Issue · opened 05 Mar', 'L3 steel erection blocked: awaiting structural members.'],
    'PH-0306': ['Photo · 06 Mar 07:58', 'Laydown area, gridline C: empty. Location and time from photo metadata.'],
    'D-0311': ['Site diary · 11 Mar', 'Partial delivery, about 40% of members. Erection resumed on grid A–C.'],
    'D-0321': ['Site diary · 21 Mar', 'L3 erection complete. Deck pour moved to 26 Mar.'],
    'P6-L3-140': ['Programme · P6', 'Activity L3-140 “Steel erection L3”: on the critical path, 0 days of float.'],
    'D-1102': ['Diary · Day 3', '“Crane slow on slew; operator says hydraulics whining.”'],
    'D-1106': ['Diary · Day 6', '“Stood down 40 min, hydraulic leak at slew ring, topped up.”'],
    'D-1109': ['Diary · Day 9', '“Stood down 25 min, same leak at slew ring.”'],
    'SM-hrs': ['Shift Manager · plant hours', 'TC-02: 11.5 h logged on Fri against 9.4 h planned.'],
    'MNT-88': ['Maintenance log', 'Last service 61 days ago; interval 45 days.']
  };
  var TOAST = {
    'Publish': 'Published to 3 projects', 'Publish to 3 projects': 'Published to 3 projects', 'Test run': 'Test run passed · 5 of 5 claims cited',
    'Draft work order': 'Work order drafted and sent for approval', 'Export evidence pack': 'Evidence pack exported · 14 sources attached',
    'Request from site': 'Request sent to the site manager', '+ Connect': 'Connector added: Procore', 'Snooze…': 'Snoozed 24 h · reason saved as feedback',
    'Show removed': 'Showing 2 removed sentences', 'Submit issue': 'Issue ISS-231 filed · assigned to Northside Drylining', 'Edit': 'Editing fields',
    'Approve': 'Approved · notice issued with 5 citations', 'Reject': 'Rejected · added to the golden set'
  };
  function toast(scr, msg) {
    var t = scr.querySelector(':scope > .s-toast');
    if (!t) { t = document.createElement('div'); t.className = 's-toast'; scr.appendChild(t); }
    t.textContent = msg; t.classList.add('show');
    clearTimeout(t._h); t._h = setTimeout(function () { t.classList.remove('show'); }, 2200);
  }
  var pop = document.createElement('div'); pop.className = 's-pop'; document.body.appendChild(pop);
  function swap(scr, i) {
    var tpl = scr.querySelector('template[data-for="' + i + '"]'), tgt = scr.querySelector('[data-swap-target]');
    if (tpl && tgt) { tgt.innerHTML = tpl.innerHTML; tgt.animate && tgt.animate([{ opacity: 0, transform: 'translateY(4px)' }, { opacity: 1, transform: 'none' }], { duration: 220, easing: 'ease-out' }); }
  }
  function applyVals(scr, el) {
    if (!el.dataset.vals) return;
    try { var v = JSON.parse(el.dataset.vals); Object.keys(v).forEach(function (k) { scr.querySelectorAll('[data-k="' + k + '"]').forEach(function (n) { n.innerHTML = v[k]; }); }); } catch (e) {}
  }
  document.querySelectorAll('.screen').forEach(function (scr) {
    if (scr.closest('.case-card__art')) return;
    if (scr.querySelector('.s-seg, .s-btn, .s-tbl tbody tr, .s-step, .p-cta, .p-tabs, .s-cite, [data-swap]')) scr.setAttribute('data-live', '');
    scr.addEventListener('click', function (e) {
      var seg = e.target.closest('.s-seg span, .p-tabs span');
      if (seg) { Array.prototype.forEach.call(seg.parentElement.children, function (c) { c.classList.toggle('on', c === seg); }); applyVals(scr, seg); if (seg.dataset.swap != null) swap(scr, seg.dataset.swap); return; }
      var side = e.target.closest('.s-side a');
      if (side) { side.parentElement.querySelectorAll('a').forEach(function (a) { a.classList.toggle('on', a === side); }); if (side.dataset.swap != null) swap(scr, side.dataset.swap); return; }
      var row = e.target.closest('.s-tbl tbody tr');
      if (row) { row.parentElement.querySelectorAll('tr').forEach(function (r) { r.classList.toggle('sel', r === row); }); if (row.dataset.swap != null) swap(scr, row.dataset.swap); return; }
      var step = e.target.closest('.s-step');
      if (step) {
        scr.querySelectorAll('.s-step').forEach(function (s) { s.classList.toggle('sel', s === step); });
        var lbl = scr.querySelector('.s-panel .s-lbl'), b = step.querySelector('b');
        if (lbl && b) lbl.textContent = 'Step · ' + b.textContent.replace(/^.*?·\s*/, '');
        if (step.dataset.swap != null) swap(scr, step.dataset.swap);
        return;
      }
      var tg = e.target.closest('.s-toggle'); if (tg) { tg.classList.toggle('on'); return; }
      var act = e.target.closest('.p-post .acts span');
      if (act) { act.classList.toggle('on'); var m = act.textContent.match(/(\D*)(\d+)/); if (m) act.textContent = m[1] + (parseInt(m[2], 10) + (act.classList.contains('on') ? 1 : -1)); return; }
      var fld = e.target.closest('.p-field.low, .p-field.miss');
      if (fld) {
        var d = fld.querySelector('div');
        if (fld.classList.contains('low')) { d.textContent = d.textContent.indexOf('Northside') > -1 ? 'Northside Drylining Ltd ✓' : d.textContent; fld.classList.remove('low'); var s = fld.querySelector('small span'); if (s) s.textContent = 'confirmed'; }
        else { d.textContent = '📷 IMG_5120.jpg attached'; fld.classList.remove('miss'); var s2 = fld.querySelector('small span'); if (s2) s2.textContent = 'added'; }
        return;
      }
      var btn = e.target.closest('.s-btn, .p-cta span, .p-mic button');
      if (btn) {
        if (btn.matches('.p-mic button')) { scr.classList.toggle('paused'); toast(scr, scr.classList.contains('paused') ? 'Recording saved · queued offline' : 'Recording…'); return; }
        var key = btn.textContent.trim(); toast(scr, btn.dataset.toast || TOAST[key] || key + ' · done');
      }
    });
    scr.addEventListener('mouseover', function (e) {
      var c = e.target.closest('.s-cite'); if (!c) return;
      var src = SOURCES[c.textContent.trim()] || ['Source · ' + c.textContent.trim(), 'Opens the original record in the project history.'];
      pop.innerHTML = '<b>' + src[0] + '</b>' + src[1];
      var r = c.getBoundingClientRect();
      pop.style.left = Math.min(Math.max(8, r.left + r.width / 2 - 120), innerWidth - 250) + 'px';
      pop.style.top = (r.bottom + 8) + 'px'; pop.style.position = 'fixed'; pop.classList.add('show');
    });
    scr.addEventListener('mouseout', function (e) { if (e.target.closest('.s-cite')) pop.classList.remove('show'); });
  });
  window.addEventListener('scroll', function () { pop.classList.remove('show'); }, { passive: true });

  /* TOC: highlight the chapter in view */
  var tocLinks = Array.prototype.slice.call(document.querySelectorAll('.toc a'));
  if (tocLinks.length && 'IntersectionObserver' in window) {
    var chObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          tocLinks.forEach(function (a) { a.classList.toggle('is-current', a.getAttribute('href') === '#' + en.target.id); });
        }
      });
    }, { rootMargin: '-30% 0px -65% 0px' });
    document.querySelectorAll('.chapter[id]').forEach(function (c) { chObs.observe(c); });
  }
})();
