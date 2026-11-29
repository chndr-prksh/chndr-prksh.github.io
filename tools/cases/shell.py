"""Shared page shell for the v2 case studies: each page brings its own body, CSS and JS."""
import os
from lib import SITE, CASES, BLURB, LOGO, ICON_SUN, ICON_MOON

V = '31'


def shell(slug, title, desc, hue, company, crumb, body, css='', js='', body_class='', hero=''):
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
  <meta name="theme-color" content="#0b0c10">
  <meta name="color-scheme" content="dark">
  <meta property="og:title" content="{title} — a case study by Chandra Prakash">
  <meta property="og:description" content="{desc}">
  <meta property="og:type" content="article">
  <meta property="og:url" content="https://chndr-prksh.github.io/work/{slug}/">
  <meta property="og:image" content="https://chndr-prksh.github.io/img/chandra.jpg">
  <link rel="icon" href="../../favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Geist:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../../styles.css?v={V}">
  <link rel="stylesheet" href="../../case.css?v={V}">
  <link rel="stylesheet" href="../../cs2.css?v={V}">
  <link rel="stylesheet" href="../../cs3.css?v={V}">
  <style>{css}</style>
</head>
<body class="{body_class}" style="--hue:#a78bfa">
  <a class="skip" href="#main">Skip to content</a>
  <div class="progress" aria-hidden="true"><span></span></div>
  <nav class="topbar" aria-label="Breadcrumb"><a href="../../#work">← Work</a><span aria-hidden="true">/</span><b>{title}</b><a class="topbar__hello" href="mailto:e2chndr@gmail.com">Say hello</a></nav>
  <nav class="secnav" id="secnav" aria-label="On this page"></nav>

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
      <span class="credits">Designed with curiosity and care. Product screens use fictional data; logos belong to their owners.</span>
      <a href="../../#work">← All work</a>
    </div>
  </footer>
  <script src="../../case.js?v={V}" defer></script>
  <script>{js}</script>
</body>
</html>
'''
    html = html.replace('<header class="sec', '<header data-toc="Overview" class="sec', 1)
    if hero:
        k = html.index('</header>', html.index('data-toc="Overview"')) + len('</header>')
        h, grad = hero if isinstance(hero, tuple) else (hero, 'linear-gradient(135deg,#2a1470,#5b3fd6 48%,#a58bff)')
        html = html[:k] + f'\n    <div class="wrap hero-shot reveal"><div class="cover-art" style="background:{grad}"><div class="cover-in">{h}</div></div></div>' + html[k:]
    d = os.path.join(SITE, 'work', slug)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(html)
    print('wrote', slug, len(html) // 1024, 'KB')


def crumbs(company, crumb):
    return f'<p class="crumbs"><a href="../../#cases">Case studies</a><span>/</span><img src="../../img/logos/{LOGO[company]}" alt="" width="22" height="22"><span>{crumb}</span></p>'


def sec_head(kicker, h2, lede=''):
    l = f'<p class="sec-lede">{lede}</p>' if lede else ''
    toc = kicker.split('—', 1)[-1].strip()
    return f'<div class="sec-head reveal" data-toc="{toc}"><p class="ch-num">{kicker}</p><h2>{h2}</h2>{l}</div>'


def meta_line(items):
    return '<dl class="meta-line">' + ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in items) + '</dl>'
