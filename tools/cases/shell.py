"""Shared page shell for the v2 case studies: each page brings its own body, CSS and JS."""
import os
from lib import SITE, CASES, BLURB, LOGO, ICON_SUN, ICON_MOON

V = '13'


def shell(slug, title, desc, hue, company, crumb, body, css='', js='', body_class=''):
    idx = [s for s, _, _ in CASES].index(slug)
    prev_s, prev_t, _ = CASES[idx - 1]
    next_s, next_t, _ = CASES[(idx + 1) % len(CASES)]
    html = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{title} · Case study · Chandra Prakash</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#0b0c10" media="(prefers-color-scheme: dark)">
  <meta name="theme-color" content="#f6f4ef" media="(prefers-color-scheme: light)">
  <meta property="og:title" content="{title} — a case study by Chandra Prakash">
  <meta property="og:description" content="{desc}">
  <meta property="og:type" content="article">
  <meta property="og:url" content="https://chndr-prksh.github.io/work/{slug}/">
  <meta property="og:image" content="https://chndr-prksh.github.io/img/chandra.jpg">
  <link rel="icon" href="../../favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400..700;1,9..144,400..600&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../../styles.css?v={V}">
  <link rel="stylesheet" href="../../case.css?v={V}">
  <link rel="stylesheet" href="../../cs2.css?v={V}">
  <style>{css}</style>
  <script>(function () {{ var t = localStorage.getItem('theme'); if (t) document.documentElement.dataset.theme = t; }})();</script>
</head>
<body class="{body_class}" style="--hue:{hue}">
  <a class="skip" href="#main">Skip to content</a>
  <div class="progress" aria-hidden="true"><span></span></div>
  <header class="nav" id="nav">
    <div class="nav__inner">
      <a class="brand" href="../../" aria-label="Chandra Prakash, home">
        <span class="brand__mark"><img src="../../img/avatar.webp" width="80" height="80" alt=""></span>
        <span class="brand__name">Chandra Prakash</span>
      </a>
      <nav class="nav__links" id="navLinks" aria-label="Primary">
        <a href="../../#cases" class="is-current">Case studies</a>
        <a href="../../#work">Projects</a>
        <a href="../../#experience">Experience</a>
        <a href="../../#contact">Contact</a>
      </nav>
      <div class="nav__actions">
        <button class="icon-btn" id="themeToggle" aria-label="Toggle color theme">{ICON_SUN}{ICON_MOON}</button>
        <button class="icon-btn menu-btn" id="menuBtn" aria-label="Open menu" aria-expanded="false" aria-controls="navLinks"><span></span><span></span></button>
      </div>
    </div>
  </header>

  <main id="main" class="cs">
{body}
    <div class="wrap">
      <nav class="next" aria-label="More case studies">
        <a href="../{prev_s}/"><small>← Previous</small><b>{prev_t}</b><span>{BLURB[prev_s]}</span></a>
        <a class="nx" href="../{next_s}/"><small>Next →</small><b>{next_t}</b><span>{BLURB[next_s]}</span></a>
      </nav>
    </div>
  </main>

  <footer class="footer">
    <div class="wrap footer__inner">
      <span>© <span id="year">2026</span> Chandra Prakash</span>
      <span class="credits">Product screens are recreated for this portfolio with fictional data. Logos are trademarks of their respective owners.</span>
      <a href="../../">Home ↑</a>
    </div>
  </footer>
  <script src="../../case.js?v={V}" defer></script>
  <script>{js}</script>
</body>
</html>
'''
    d = os.path.join(SITE, 'work', slug)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(html)
    print('wrote', slug, len(html) // 1024, 'KB')


def crumbs(company, crumb):
    return f'<p class="crumbs"><a href="../../#cases">Case studies</a><span>/</span><img src="../../img/logos/{LOGO[company]}" alt="" width="22" height="22"><span>{crumb}</span></p>'


def sec_head(kicker, h2, lede=''):
    l = f'<p class="sec-lede">{lede}</p>' if lede else ''
    return f'<div class="sec-head reveal"><p class="ch-num">{kicker}</p><h2>{h2}</h2>{l}</div>'


def meta_line(items):
    return '<dl class="meta-line">' + ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in items) + '</dl>'
