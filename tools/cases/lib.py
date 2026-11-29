"""Tiny static generator for the case-study pages. Output is plain HTML in the site repo."""
import os

SITE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
V = '10'

CASES = [
    ('agent-platform', 'Enterprise AI Agent Platform', 'Laminar'),
    ('claims-agent', 'Claims Agent', 'Laminar'),
    ('predictive-maintenance', 'Predictive Maintenance Agent', 'Laminar'),
    ('voice-to-forms', 'On-prem Voice to Forms', 'Laminar'),
    ('trinkerr-feed', 'Personalized Feed', 'Trinkerr'),
]
BLURB = {
    'agent-platform': 'Data pipeline, agent builder, Policy Studio, evals',
    'claims-agent': 'Cited evidence packs from site records',
    'predictive-maintenance': 'Failure risk from daily reports',
    'voice-to-forms': 'Speech to structured forms, inside the customer network',
    'trinkerr-feed': 'From chronological to a ranked feed for 1M+ traders',
}
LOGO = {'Laminar': 'laminar-dark.png', 'Trinkerr': 'trinkerr-dark.svg'}

ICON_SUN = '<svg class="i-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>'
ICON_MOON = '<svg class="i-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>'


def chapter(cid, num, label, h2, body):
    return f'''
        <section class="chapter" id="{cid}">
          <p class="ch-num">{num} — {label}</p>
          <h2>{h2}</h2>
          {body}
        </section>'''


def table(head, rows, pick=None):
    th = ''.join(f'<th>{h}</th>' for h in head)
    out = []
    for i, r in enumerate(rows):
        cls = ' class="pick"' if pick is not None and i == pick else ''
        out.append(f'<tr{cls}>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>')
    return f'<div class="tbl-wrap"><table class="tbl"><thead><tr>{th}</tr></thead><tbody>{"".join(out)}</tbody></table></div>'


def insights(items):
    out = []
    for i, (h, p, so) in enumerate(items, 1):
        out.append(f'<div class="insight"><i>{i:02d}</i><h4>{h}</h4><p>{p}</p><p class="so">{so}</p></div>')
    return '<div class="insights">' + ''.join(out) + '</div>'


def decisions(items):
    out = []
    for tag, h, p, t in items:
        out.append(f'<div class="decision"><b>{tag}</b><div><h4>{h}</h4><p>{p}</p><p class="tradeoff"><em>Trade-off</em>{t}</p></div></div>')
    return '<div class="decisions">' + ''.join(out) + '</div>'


def evalstack(items):
    out = []
    for i, (b, p, when) in enumerate(items, 1):
        out.append(f'<div><i>L{i}</i><b>{b}</b><p>{p}</p><span class="when">{when}</span></div>')
    return '<div class="evalstack">' + ''.join(out) + '</div>'


def mtree(ns, ns_small, inputs, guards):
    li = lambda xs: ''.join(f'<li>{a}<span>{b}</span></li>' for a, b in xs)
    return f'''<div class="mtree">
            <div class="ns"><h5>North star</h5><p>{ns}</p><small>{ns_small}</small></div>
            <div><h5>Input metrics — what we move</h5><ul>{li(inputs)}</ul></div>
            <div class="guard"><h5>Guardrails — what must not break</h5><ul>{li(guards)}</ul></div>
          </div>'''


def phases(items):
    out = []
    for i, (small, h, p, gate) in enumerate(items):
        out.append(f'<div class="phase{" done" if i < len(items) else ""}"><small>{small}</small><h4>{h}</h4><p>{p}</p><p class="gate">{gate}</p></div>')
    return f'<div class="phases" style="--n:{len(items)}">' + ''.join(out) + '</div>'


def ba(before, after):
    li = lambda xs: ''.join(f'<li>{x}</li>' for x in xs)
    return f'<div class="ba"><div><h5>Before</h5><ol>{li(before)}</ol></div><div class="after"><h5>After</h5><ol>{li(after)}</ol></div></div>'


def learn(items):
    return '<div class="learn">' + ''.join(f'<div><i>{i}</i><div><h4>{h}</h4><p>{p}</p></div></div>' for i, (h, p) in enumerate(items, 1)) + '</div>'


def fig(inner, num, cap):
    return f'<figure class="fig">{inner}<figcaption><b>Fig. {num}</b><span>{cap}</span></figcaption></figure>'


def node(title, sub='', kind='', small=''):
    k = f' node--{kind}' if kind else ''
    sm = f'<small>{small}</small>' if small else ''
    return f'<div class="node{k}">{sm}<b>{title}</b><span>{sub}</span></div>'


def row(nodes, chain=False):
    return f'<div class="flow__row{" chain" if chain else ""}" style="--cols:{len(nodes)}">' + ''.join(nodes) + '</div>'


def tldr(problem, bet, result):
    return f'<div class="tldr"><div><h4>Problem</h4><p>{problem}</p></div><div><h4>The bet</h4><p>{bet}</p></div><div><h4>Result</h4><p>{result}</p></div></div>'


def reframe(frm, to):
    return f'<div class="reframe"><div><small>The ask, as it arrived</small><p>{frm}</p></div><div class="arrow">→</div><div class="to"><small>The problem, reframed</small><p>{to}</p></div></div>'


def statement(label, text):
    return f'<div class="statement"><small>{label}</small><p>{text}</p></div>'


def prose(*ps):
    return '<div class="prose">' + ''.join(ps) + '</div>'


def bar(url):
    return f'<div class="s-bar"><span class="lights"><i></i><i></i><i></i></span><span class="url">{url}</span></div>'


def page(c):
    slug = c['slug']
    idx = [s for s, _, _ in CASES].index(slug)
    prev_s, prev_t, _ = CASES[idx - 1]
    next_s, next_t, _ = CASES[(idx + 1) % len(CASES)]
    toc = ''.join(f'<li><a href="#{cid}">{lab}</a></li>' for cid, lab, *_ in c['chapters'])
    chapters = ''.join(chapter(cid, f'{i:02d}', lab, h2, body) for i, (cid, lab, h2, body) in enumerate(c['chapters'], 1))
    meta = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in c['meta'])
    oc = c['outcomes']
    outs = ''.join(f'<div class="outcome{" outcome--qual" if q else ""}"><b>{b}</b><span>{s}</span></div>' for b, s, q in oc)
    company = c['company']
    html = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{c['title']} · Case study · Chandra Prakash</title>
  <meta name="description" content="{c['desc']}">
  <meta name="theme-color" content="#0b0c10" media="(prefers-color-scheme: dark)">
  <meta name="theme-color" content="#f6f4ef" media="(prefers-color-scheme: light)">
  <meta property="og:title" content="{c['title']} — a case study by Chandra Prakash">
  <meta property="og:description" content="{c['desc']}">
  <meta property="og:type" content="article">
  <meta property="og:url" content="https://chndr-prksh.github.io/work/{slug}/">
  <meta property="og:image" content="https://chndr-prksh.github.io/img/chandra.jpg">
  <link rel="icon" href="../../favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400..700;1,9..144,400..600&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../../styles.css?v={V}">
  <link rel="stylesheet" href="../../case.css?v={V}">
  <script>(function () {{ var t = localStorage.getItem('theme'); if (t) document.documentElement.dataset.theme = t; }})();</script>
</head>
<body style="--hue:{c['hue']}">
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
    <header class="cs-hero">
      <div class="wrap">
        <p class="crumbs"><a href="../../#cases">Case studies</a><span>/</span><img src="../../img/logos/{LOGO[company]}" alt="" width="22" height="22"><span>{c['crumb']}</span></p>
        <h1>{c['h1']}</h1>
        <p class="cs-dek">{c['dek']}</p>
        <dl class="cs-meta">{meta}</dl>
        <div class="outcomes" style="--n:{len(oc)}">{outs}</div>
        {c.get('hero_note', '')}
      </div>
    </header>

    <div class="wrap cs-body">
      <aside class="toc" aria-label="On this page"><p>On this page</p><ol>{toc}</ol></aside>
      <article class="content">{chapters}

        <nav class="next" aria-label="More case studies">
          <a href="../{prev_s}/"><small>← Previous</small><b>{prev_t}</b><span>{BLURB[prev_s]}</span></a>
          <a class="nx" href="../{next_s}/"><small>Next →</small><b>{next_t}</b><span>{BLURB[next_s]}</span></a>
        </nav>
      </article>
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
</body>
</html>
'''
    d = os.path.join(SITE, 'work', slug)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(html)
    print('wrote', slug, len(html) // 1024, 'KB')
