"""Builds index.html in the v2 design system (ds.css)."""
import os, re
from lib import SITE
import screens2
from c1_platform import builder
from c4_voice import phone2
from c5_trinkerr import feed as feed_phone

V = '36'

def strip_live(html):  # tile art is decorative: no templates, no nested links
    html = re.sub(r'<template[\s\S]*?</template>', '', html)
    html = re.sub(r'<a(\s|>)', r'<span\1', html).replace('</a>', '</span>')
    return html

def spark(x, y, sm=False):
    return f'<i class="spark{" sm" if sm else ""}" style="left:{x}%;top:{y}%"></i>'

def logo(img, name):
    return f'<span class="logo"><img src="{img}" alt="">{name}</span>'

def case_tile(cat, href, bg, stage_html, stage_pos, lg, meta, title, desc, res):
    r = ''.join(f'<span><b>{a}</b> {b}</span>' for a, b in res)
    return f'''
      <a class="tile reveal" data-cat="{cat}" href="{href}">
        <div class="art" style="background:{bg}">{lg}
          {spark(86, 14)}{spark(92, 30, True)}{spark(8, 82, True)}
          <div class="stage" style="{stage_pos}" aria-hidden="true">{stage_html}</div>
        </div>
        <div class="info"><p class="meta">{meta}</p><h3>{title}</h3><p>{desc}</p><div class="res">{r}</div></div>
      </a>'''

def exp_tile(href, art, meta, title, desc, ext=True):
    t = ' target="_blank" rel="noopener"' if ext else ''
    return f'''
      <a class="tile reveal" href="{href}"{t}>
        <div class="art">{art}</div>
        <div class="info"><p class="meta">{meta}</p><h3>{title}</h3><p>{desc}</p></div>
      </a>'''

L = 'img/logos/laminar-dark.png'
T = 'img/logos/trinkerr-dark.svg'
G = 'https://github.com/chndr-prksh/'

cases = ''.join([
    case_tile('enterprise', 'work/agent-platform/', 'linear-gradient(135deg,#2a1470 0%,#5b3fd6 48%,#a58bff 100%)',
              strip_live(builder), 'left:13%;top:20%', logo(L, 'Laminar'),
              'Enterprise AI · Agent platform · Governance', 'Enterprise AI Agent Platform',
              'A 0→1 platform that lets 100+ enterprises build governed, purpose-built agents on their own project data.',
              [('$3M', 'ARR'), ('&gt;80%', 'task completion'), ('61→84%', 'acceptance')]),
    case_tile('enterprise', 'work/predictive-maintenance/', 'linear-gradient(135deg,#032b27 0%,#0f766e 52%,#5eead4 100%)',
              strip_live(screens2.asset_board()), 'left:13%;top:20%', logo(L, 'Laminar'),
              'Enterprise AI · Field operations · Predictive', 'Predictive Maintenance Agent',
              'Reads daily site diaries, scores failure risk for every asset and ranks it by the work a breakdown would stop.',
              [('LLM', '+ calibrated model'), ('Alert', 'budget')]),
    case_tile('enterprise', 'work/voice-to-forms/', 'linear-gradient(135deg,#071f52 0%,#1d4ed8 52%,#7cb7ff 100%)',
              strip_live(screens2.issue_inbox()), 'left:13%;top:20%', logo(L, 'Laminar'),
              'Enterprise AI · Voice · On-prem', 'On-prem Voice to Forms',
              'Speech to structured issues and forms on site, with every model running inside the customer’s network.',
              [('0 bytes', 'leave the network'), ('Any', 'form')]),
    case_tile('enterprise', 'work/claims-agent/', 'linear-gradient(135deg,#5a1606 0%,#ea580c 55%,#fdba74 100%)',
              strip_live(screens2.evidence_pack()), 'left:13%;top:20%', logo(L, 'Laminar'),
              'Enterprise AI · Multimodal RAG · Multi-agent', 'Claims Agent',
              'Turns scattered site records into a dated, cited claim chronology, and flags where the evidence is thin.',
              [('Every', 'fact cited'), ('Gaps', 'flagged early')]),
    case_tile('consumer', 'work/trinkerr-feed/', 'linear-gradient(135deg,#3b1206 0%,#d97706 55%,#fcd34d 100%)',
              strip_live(f'<div style="display:flex;gap:48px">{feed_phone}{screens2.creator_phone()}</div>'), 'left:24%;top:12%', logo(T, 'Trinkerr'),
              'Consumer · Ranking · Experimentation', 'Personalized Feed',
              'Moved a social network for 1M+ traders from a chronological feed to one ranked for value, not hype.',
              [('+15%', 'session time'), ('+12%', 'retention'), ('+31%', 'creators')]),
])

def shot(img, bg):
    return f'<div style="position:absolute;inset:0;background:{bg}"></div><div class="frame"><span class="bar"><i></i><i></i><i></i></span><img class="sc" src="{img}" alt="" loading="lazy"></div>'

evoo_art = '''<div style="position:absolute;inset:0;background:linear-gradient(135deg,#120a33 0%,#3b1f9e 55%,#8b6cf5 100%)"></div>
  <div class="evoo"><img src="img/logos/evoo.webp" alt=""><div class="wv">''' + ''.join(f'<i style="--h:{h}"></i>' for h in [.3,.55,.8,.45,.95,.6,.35,.75,.5,.9,.4,.65,.85,.45,.3]) + '''</div></div>
  <p class="evoo-cap">Hold fn. Speak. It types what you meant.</p>'''
chat_art = '''<div style="position:absolute;inset:0;background:linear-gradient(135deg,#3a1206 0%,#c2410c 55%,#fb923c 100%)"></div>
  <div class="chat"><div class="b me">What are the delay risks on Level 3?</div><div class="b ai">Steel delivery and a crane permit are the two open risks. <span><u>report.pdf</u><u>rfi-log.xlsx</u></span></div><div class="b me sm">Draft a mitigation agent for it</div></div>'''
code_art = lambda lines, bg: f'<div style="position:absolute;inset:0;background:{bg}"></div><pre class="term">{lines}</pre>'

exps = ''.join([
    exp_tile('https://chndr-prksh.github.io/evoo/', evoo_art, 'On-device AI · Own fine-tuned model', 'EVOO', 'Private voice dictation for Mac. 349+ downloads, and my own model on Hugging Face.'),
    exp_tile('https://chndr-prksh.github.io/murmur/', shot('img/exp/murmur.webp', 'linear-gradient(135deg,#0b0b1e,#312e81 60%,#6366f1)'), 'AI forecasting · Simulation', 'MURMUR', 'News-grounded forecasts, with a crowd of a million simulated people reacting in your browser.'),
    exp_tile('https://shape-ai-chat-286222700686.us-west1.run.app/', chat_art, 'Enterprise AI · RAG · Agents', 'ENTERPRISE AI CHAT AGENT', 'Chat with your documents, then spin up agents that act on them.'),
    exp_tile('https://chndr-prksh.github.io/facet/', shot('img/exp/facet.webp', 'linear-gradient(135deg,#0d1a0a,#3f6212 60%,#a3e635)'), 'Developer tools · CLI + MCP', 'FACET', 'See any site on 290+ screens at once and catch layout bugs. Agents can use it too.'),
    exp_tile('https://chndr-prksh.github.io/ledgerline/', shot('img/exp/ledgerline.webp', 'linear-gradient(135deg,#071a2e,#0e4a7a 60%,#38bdf8)'), 'Markets · Rule-based signals', 'LEDGERLINE', 'Daily US and NSE stock signals, published on the record. Not financial advice.'),
    exp_tile('https://chndr-prksh.github.io/pigeonai/', shot('img/exp/pigeonai.webp', 'linear-gradient(135deg,#0a1530,#1e3a8a 60%,#60a5fa)'), 'Markets · Scanners', 'PIGEONAI', '53 technical scans for NSE stocks, with market breadth and charts.'),
    exp_tile(G + 'shipgate', code_art('<b>$ shipgate run answer-quality</b>\nloading golden set + calibrated judge…\nanswer acceptance     84%   ✓ ≥ 80%\nagent task completion &gt;80%  ✓ ≥ 80%\ncritical incidents    0     ✓ = 0\n<em>GO · exit 0</em>', 'linear-gradient(135deg,#140a33,#4c1d95 60%,#a78bfa)'), 'AI evals · CI', 'SHIPGATE', 'A go / no-go eval gate for AI features in CI: define “good” before you ship.'),
    exp_tile(G + 'Lookout-Assist', code_art('<b>📷 Lookout Assist</b>\n“What am I looking at?”\n→ A pedestrian crossing, signal is red.\n→ Two steps ahead: a kerb.\n<em>multimodal · on camera</em>', 'linear-gradient(135deg,#1a0b26,#86198f 60%,#e879f9)'), 'AI · Multimodal', 'LOOKOUT ASSIST', 'Point your camera and understand what you see.'),
])

steps = [
    ('<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>', 'Start with the human and business problem.', 'Who is stuck, what it costs, and how we’ll know it’s fixed.'),
    ('<path d="M12 3l2.2 5.4L20 9l-4.4 3.8L17 19l-5-3-5 3 1.4-6.2L4 9l5.8-.6z"/>', 'Find where AI creates genuine value.', 'Often it’s one step in a workflow, not a chatbot on top.'),
    ('<rect x="4" y="4" width="16" height="16" rx="3"/><path d="M4 10h16M10 10v10"/>', 'Define AI’s role and the human’s control.', 'Autonomy per action, with escalation when unsure.'),
    ('<circle cx="12" cy="12" r="3"/><path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/>', 'Define “good” before shipping.', 'Golden sets, calibrated judges and a release gate.'),
    ('<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3M11 8v6M8 11h6"/>', 'Launch in stages and measure outcomes.', 'Shadow, pilot, then scale, watching guardrails.'),
]
steps_html = ''.join(f'<div class="step reveal"><span class="ic"><svg viewBox="0 0 24 24">{i}</svg></span><p>{t}<small>{s}</small></p></div>' for i, t, s in steps)

ARROW = '<span class="arrow" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span>'
def xp(href, lg, role, when, desc, res):
    r = ''.join(f'<span><b>{a}</b> {b}</span>' for a, b in res)
    tag = 'a' if href else 'div'
    h = f' href="{href}"' if href else ''
    return f'<{tag} class="xp reveal"{h}><span class="lg"><img src="{lg}" alt=""></span><div><strong>{role}</strong><span class="when">{when}</span><p>{desc}</p><div class="res">{r}</div></div>{ARROW if href else ""}</{tag}>'

xps = ''.join([
    xp('#work', L, 'Senior AI Product Manager · Laminar', 'Dec 2023 — Jul 2026 · San Francisco',
       'Owned the AI portfolio for a work-management platform serving 100+ enterprises with $10B+ in annual project value: agents, multimodal RAG, evals and governance.',
       [('$3M', 'incremental ARR'), ('61→84%', 'acceptance'), ('&gt;80%', 'task completion')]),
    xp('work/trinkerr-feed/', T, 'Technical Product Manager · Trinkerr', 'Apr 2021 — Dec 2023 · Bangalore',
       'Fintech, Accel-backed Series A, 1M+ users. Launched a social network for traders, then a personalized feed and creator growth.',
       [('+15%', 'session time'), ('+12%', 'retention'), ('+31%', 'creators')]),
    xp('', 'img/logos/inveskia-dark.png', 'Co-Founder, Head of Product & Tech · Inveskia Trading', 'Jul 2017 — Mar 2021 · Bangalore',
       'Built and monetized a stock analytics platform from 0→1: scanners, portfolio tracking and trader workflows in one place.',
       [('$60K', 'ARR')]),
    xp(G, 'img/avatar.webp', 'Builder · Open source', 'Ongoing', 'I build what I spec: evals tooling, on-device AI, developer tools and market signals, all public on GitHub.',
       [('8+', 'shipped tools')]),
])

clients = [('img/logos/amazon.svg', 'Amazon', 'Data centers', 74), ('img/logos/google.svg', 'Google', 'Data centers', 74), ('img/logos/rolls-royce.svg', 'Rolls-Royce', 'Nuclear', 26),
           ('img/logos/balfour-beatty.svg', 'Balfour Beatty', 'Infrastructure', 130), (None, 'EMICO', 'Engineering', 0), ('img/logos/technip.svg', 'Technip', 'Energy', 96)]
def cm_items(hidden=False):
    out = ''
    for src, n, tag, w in clients:
        lg = f'<span class="cm-logo" style="--src:url({src});--w:{w}px" role="img" aria-label="{n}"></span>' if src else f'<span class="cm-word">{n}</span>'
        out += f'<li class="cm-item"{" aria-hidden=true" if hidden else ""}>{lg}<span class="cm-tag">{tag}</span></li>'
    return out
cm = f'<ul class="cm-group">{cm_items()}</ul><ul class="cm-group" aria-hidden="true">{cm_items(True)}</ul>'

DECK = open(os.path.join(os.path.dirname(__file__), 'parts', 'deck.html')).read().strip().replace(' reveal', '')
CLIENTS = ''.join((f'<span class="cm-logo" style="--src:url({src});--w:{w}px" role="img" aria-label="{n}" title="{n} · {tag}"></span>' if src else f'<span class="cm-word" title="{n} · {tag}">{n}</span>') for src, n, tag, w in clients)
html = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>Chandra Prakash — Senior AI Product Manager</title>
  <meta name="description" content="Chandra Prakash, Senior AI Product Manager. 9+ years shipping 0→1 AI products: enterprise agents, multimodal RAG, evals and governance. Case studies and open-source work.">
  <meta name="theme-color" content="#0d0e12">
  <meta name="color-scheme" content="dark">
  <meta property="og:title" content="Chandra Prakash — Senior AI Product Manager">
  <meta property="og:description" content="Enterprise AI agents, multimodal RAG and evals, plus working open-source tools.">
  <meta property="og:type" content="website">
  <meta property="og:url" content="https://chndr-prksh.github.io/">
  <meta property="og:image" content="https://chndr-prksh.github.io/img/chandra.jpg">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Geist:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="case.css?v={V}">
  <link rel="stylesheet" href="ds.css?v={V}">
  <link rel="stylesheet" href="home.css?v={V}">
  <style>{screens2.CSS}</style>
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="nav">
    <a class="brand" href="#home" aria-label="Chandra Prakash, home"><img src="img/avatar.webp" alt="" width="36" height="36"><span>Chandra Prakash</span></a>
    <nav class="links" id="navLinks" aria-label="Main navigation">
      <a href="#work">Work</a><a href="#experiments">Experiments</a><a href="#thinking">How I Think</a><a href="#experience">Experience</a>
      <a href="https://www.linkedin.com/in/chndrprksh/" target="_blank" rel="noopener">LinkedIn ↗</a>
      <a class="btn-pill" href="mailto:e2chndr@gmail.com">Say hello</a>
    </nav>
    <button class="menu" id="menuBtn" aria-label="Open navigation" aria-expanded="false" aria-controls="navLinks">☰</button>
  </header>

  <main id="main">
    <section class="hero" id="home">
      <div class="hero-grid">
      <div class="hero-text">
      <div class="eyebrow"><span class="status"></span> Senior AI Product Manager · San Francisco, CA</div>
      <h1>I build AI products <span class="accent">— and the tools behind them.</span></h1>
      <p class="lede">9+ years shipping <strong>0→1 AI/ML products</strong> (agents, multimodal RAG and evals) for complex, real-world problems, most recently at <span class="at-chip"><img src="{L}" alt="">Laminar</span>. I also build what I spec.</p>
      <div class="actions">
        <a class="btn-pill" href="#work">Read case studies ↓</a>
        <button class="text-btn" id="aboutToggle" type="button" aria-expanded="false" aria-controls="about">A little about me</button>
      </div>
      <div class="about" id="about" hidden>
        <p>Hi, I’m Chandra — <span class="grad">product manager by profession, builder by default.</span></p>
        <p>I like untangling messy, high-stakes workflows (construction claims, plant breakdowns, trading feeds) and finding the one place where AI genuinely helps.</p>
        <p>I also build what I spec. Evals tooling, on-device voice AI and developer tools all live on my GitHub, because prototypes settle debates faster than documents.</p>
      </div>
      <div class="proof">
        <div class="pgrp"><span class="plbl">Studied at</span><ul class="logos">
          <li data-name="UW Foster School of Business"><img src="img/edu/uw-dark.svg" alt="University of Washington"></li>
          <li class="w" data-name="Indian School of Business"><img src="img/edu/isb-dark.png" alt="Indian School of Business"></li>
          <li data-name="University of Delhi"><img src="img/edu/du-dark.png" alt="University of Delhi"></li>
        </ul></div>
      </div>
      </div>
      {DECK}
      </div>
      <section class="signals-board" aria-label="At a glance">
        <div class="sb">
          <div class="sb-c"><span class="sb-k">Experience</span><b>9+ yrs</b><p>0→1 AI/ML and data products · Senior AI PM, ex-founder</p></div>
          <div class="sb-c"><span class="sb-k">Business impact</span><b>$3M ARR</b><p>from packaged AI tiers I launched</p></div>
          <div class="sb-c"><span class="sb-k">AI quality</span><b>61→84%</b><p>answer acceptance · &gt;80% agent task completion · ≈0 critical incidents</p></div>
          <div class="sb-c"><span class="sb-k">Scale</span><b>100+</b><p>enterprise tenants ($10B+ project value) · 1M+ users at Trinkerr</p></div>
        </div>
        <div class="sb-row">
          <div class="sb-dom"><span class="sb-k">Domains</span><span class="chips"><i>Enterprise SaaS</i><i>Construction &amp; infrastructure</i><i>Data centers &amp; nuclear</i><i>Fintech &amp; trading</i></span></div>
          <div class="sb-cl"><span class="sb-k">AI used on projects for</span><span class="cl-logos">{CLIENTS}</span></div>
        </div>
      </section>
    </section>

    <section class="section" id="work">
      <div class="section-head reveal"><h2>Complexity, made<br>more human.</h2><p class="intro">A selection of AI products I led, across enterprise agents, field operations and consumer fintech. Each case study runs from the first signal to measured impact.</p></div>
      <div class="filters" role="group" aria-label="Filter work"><button class="filter is-active" data-filter="all" aria-pressed="true">All</button><button class="filter" data-filter="enterprise" aria-pressed="false">Enterprise AI</button><button class="filter" data-filter="consumer" aria-pressed="false">Consumer</button></div>
      <div class="grid" id="workGrid">{cases}
      </div>
    </section>

    <section class="section" id="experiments">
      <div class="section-head reveal"><h2>Curiosity, in progress.</h2><p class="intro">Things I build in public, exploring how product, code and AI come together. Every one is a working tool with source code.</p></div>
      <div class="grid">{exps}
      </div>
    </section>

    <section class="section" id="thinking">
      <div class="section-head reveal"><h2>Start with the real thing.</h2><p class="intro">AI is a material, not a starting point. The work begins with people, context, and a measurable reason to ship.</p></div>
      <div class="steps">{steps_html}</div>
    </section>

    <section class="section" id="experience">
      <div class="section-head reveal"><h2>Where I’ve done the work.</h2><p class="intro">9+ years turning customer problems into 0→1 AI and data products.</p></div>
      <div class="cards">{xps}</div>
      <div class="edu reveal">
        <div><img src="img/edu/uw-dark.svg" alt="University of Washington"><span><b>MS, Business Analytics</b>Foster School of Business · 2027</span></div>
        <div><img src="img/edu/isb-dark.png" alt="Indian School of Business"><span><b>Product Management</b>Indian School of Business · 2023</span></div>
        <div><img src="img/edu/du-dark.png" alt="University of Delhi"><span><b>BSc, Economics &amp; Maths</b>University of Delhi · 2017</span></div>
      </div>
    </section>

    <section class="section" id="contact">
      <div class="contact reveal">
        <h2>Building something with AI?<br><em>Let’s talk!</em></h2>
        <p class="intro">I’d love to hear what you’re working on.</p>
        <div class="actions"><a class="btn-pill" href="mailto:e2chndr@gmail.com">Say hello</a><a class="btn-ghost" href="https://www.linkedin.com/in/chndrprksh/" target="_blank" rel="noopener">LinkedIn ↗</a><a class="btn-ghost" href="https://github.com/chndr-prksh" target="_blank" rel="noopener">GitHub ↗</a></div>
      </div>
    </section>
  </main>

  <footer><span>© <span id="year">2026</span> Chandra Prakash</span><span>Designed with curiosity and care. Product screens use fictional data; logos belong to their owners.</span><a href="#home">Back to top ↑</a></footer>
  <script src="home.js?v={V}" defer></script>
</body>
</html>
'''
open(os.path.join(SITE, 'index.html'), 'w').write(html)
print('index.html', len(html) // 1024, 'KB')
