"""Predictive maintenance — told as a replay of the breakdown that didn't happen."""
import json
from lib import mtree
from shell import shell, crumbs, sec_head, meta_line
import screens2

DAYS = [
    # day, weekday, risk, note, signals, event, kind
    (1, 'Mon', .18, 'TC-02 normal. Lifted L5 rebar cages.', [], 'Scored nightly from the day’s diaries.', ''),
    (2, 'Tue', .19, '', [], 'No new signals.', ''),
    (3, 'Wed', .31, 'Crane slow on slew this morning; operator says hydraulics whining.', ['hydraulics', 'slow slew', 'operator report'], 'First signal extracted from free text.', 'sig'),
    (4, 'Thu', .30, 'Normal.', [], 'No new signals.', ''),
    (5, 'Fri', .34, 'Long day. Crane on 11.5 h for the L5 pour.', ['hours 22% over plan'], 'Hours above plan add wear.', 'sig'),
    (6, 'Sat', .47, 'TC-02 stood down 40 min, hydraulic leak at slew ring, topped up and resumed.', ['hydraulics', 'leak', 'downtime 40 min'], 'Second hydraulic signal in 4 days.', 'sig'),
    (7, 'Sun', .49, '', [], 'No site work; risk holds.', ''),
    (8, 'Mon', .55, 'Sluggish hoist first thing, fine once warm.', ['hydraulics', 'sluggish'], 'Pattern: three hydraulic notes in six days.', 'sig'),
    (9, 'Tue', .72, 'Stood down 25 min, same leak at slew ring.', ['hydraulics', 'leak', 'repeat fault'], 'Risk crosses 0.65 and TC-02 is needed for Thursday’s L6 pour with 0 days of float, so an alert goes out (4 of 6 this week).', 'alert'),
    (10, 'Wed', .72, 'Plant manager approved the drafted work order.', ['work order approved'], 'Inspection booked into tomorrow’s planned 2-hour downtime.', 'act'),
    (11, 'Thu', .21, 'Fitter replaced a worn slew-ring seal. No leak after test.', ['repair done'], 'Outcome logged and used as a training label.', 'act'),
    (12, 'Fri', .17, 'Normal.', [], 'Risk back to baseline.', ''),
    (13, 'Sat', .15, 'L6 slab pour complete. Crane on all day.', [], 'Critical-path pour completed on schedule.', 'win'),
    (14, 'Sun', .14, '', [], '', ''),
]
data = json.dumps([dict(d=d, w=w, r=r, n=n, s=s, e=e, k=k) for d, w, r, n, s, e, k in DAYS])

alert = '''<div class="screen alertcard">
  <div class="s-main" style="padding:16px 18px">
    <div class="s-row"><span class="s-pill bad sdot">Plant risk · high</span><span class="s-faint">Tue 07:40 · 4 of 6 this week</span></div>
    <h6 style="margin:10px 0 2px;font-size:16px">TC-02 Tower crane is likely to fail before Thursday’s L6 pour</h6>
    <p class="s-muted">Risk 0.72 · likely window Fri to next Tue · next planned service in 15 days</p>
    <div class="callout-row"><span class="cnum">1</span><div><span class="s-lbl">Why</span>Hydraulic slowness or leaks noted on 4 of the last 7 days <span class="s-cite">D-03</span><span class="s-cite">D-06</span><span class="s-cite">D-08</span><span class="s-cite">D-09</span>; hours 22% over plan <span class="s-cite">SM-hrs</span></div></div>
    <div class="callout-row"><span class="cnum">2</span><div><span class="s-lbl">What it would stop</span><b>L6 slab pour, Thu</b>: critical path, 0 days of float, 14 operatives</div></div>
    <div class="callout-row"><span class="cnum">3</span><div><span class="s-lbl">Recommended window</span>Inspect the slew-ring hydraulics during <b>Wed 13:00–15:00</b>, the planned crane downtime</div></div>
    <div class="callout-row"><span class="cnum">4</span><div style="display:flex;gap:6px;flex-wrap:wrap"><span class="s-btn pri">Draft work order</span><span class="s-btn">Snooze, with a reason…</span></div></div>
  </div></div>'''

notes = [
    ('1', 'Every claim is cited', 'The plant manager can open the diary lines behind the score. Without citations, nobody acted on a number.'),
    ('2', 'Impact before probability', 'The headline is what a failure would stop. A likely failure on non-critical work waits; the same failure before a zero-float pour can’t.'),
    ('3', 'A time, not just a warning', 'The recommendation fits into downtime that’s already planned, so acting costs nothing in production.'),
    ('4', 'Snooze is a label', 'A snooze needs a reason, and those reasons became training data and the main signal of alert fatigue.'),
]
anno = ''.join(f'<div class="anno"><span class="cnum">{n}</span><div><h4>{h}</h4><p>{p}</p></div></div>' for n, h, p in notes)

body = f'''
    <header class="sec pm-hero">
      <div class="wrap">
        {crumbs('Laminar', 'Laminar')}
        <p class="pm-kicker">Asset TC-02 · tower crane · Riverside Data Hall</p>
        <h1 class="h1">The breakdown <em>that didn’t happen</em></h1>
        <p class="sec-lede">When a crane fails, a whole crew stands still. The warning signs were already in the daily diaries. Nobody was reading them together. I led an agent that does, and this is one replay of it working, day by day.</p>
        {meta_line([('Role', 'Senior AI PM · 0→1 owner'), ('Users', 'Plant managers, site managers, planners'), ('Approach', 'LLM signal extraction · calibrated risk model · LLM explanations')])}
      </div>
    </header>

    <section class="sec sec--tint replay" id="replay">
      <div class="wrap">
        <div class="replay__top">
          <div><p class="ch-num">01 — Replay</p><h2 class="h2">14 days in the life of one crane</h2></div>
          <div class="replay__ctl"><button class="pill-btn" id="play">▶ Play the 14 days</button><span class="s-faint">or click any day</span></div>
        </div>
        <div class="console2">
          <div class="chart" id="chart" role="img" aria-label="Risk score for crane TC-02 rising over nine days, an alert on day 9, repair on day 11, and the pour completed on day 13"></div>
          <div class="days" id="days"></div>
          <div class="panel2">
            <div class="p2__day"><span id="pDay">Day 9 · Tue</span><b id="pRisk">0.72</b><small>failure risk</small></div>
            <div class="p2__col"><span class="lbl">Site diary</span><p id="pNote" class="quote"></p></div>
            <div class="p2__col"><span class="lbl">Signals the LLM extracted</span><div id="pSig" class="chips"></div></div>
            <div class="p2__col"><span class="lbl">What the system did</span><p id="pEv"></p></div>
          </div>
          <div class="versus">
            <div><span class="lbl">Predicted failure window</span><b>Day 12 to Day 16</b></div>
            <div class="vs">before</div>
            <div><span class="lbl">Next planned service</span><b>Day 24</b></div>
            <div class="verdict2">Fails before its service, so act now, inside planned downtime.</div>
          </div>
        </div>
        <p class="footnote">Illustrative replay with fictional data, built the way the product worked.</p>
      </div>
    </section>

    <section class="sec">
      <div class="wrap">
        {sec_head('02 — The product', 'The board a planner opens <em>every morning</em>',
                  'Assets are ranked by what a failure would stop on the schedule, not just by risk. Click any asset to see why it’s flagged, then draft the work order.')}
        <div class="scroll-x reveal">{screens2.asset_board()}</div>
      </div>
    </section>

    <section class="sec sec--tint">
      <div class="wrap">
        {sec_head('03 — The key decision', 'LLMs read and explain. <em>A model predicts.</em>',
                  'The tempting pitch was “ask the LLM if the crane will fail”. But an LLM isn’t a calibrated forecaster, and you can’t backtest a vibe. So I split the work three ways, each part doing what it’s good at.')}
        <div class="labour">
          <div class="lab"><small>Step 1 · LLM</small><h4>Read</h4><div class="io"><span class="in">“stood down 25 min, same leak at slew ring”</span><span class="arr">↓</span><span class="out">{{asset: TC-02, component: slew-ring hydraulics, symptom: leak, repeat: true, downtime_min: 25}}</span></div><p>Turns messy diary text into typed events. Checked against labelled notes.</p></div>
          <div class="lab lab--hot"><small>Step 2 · Calibrated model</small><h4>Predict</h4><div class="io"><span class="in">event counts · trend · hours vs. plan · days since service</span><span class="arr">↓</span><span class="out">risk 0.72: calibrated, so 0.72 means about a 72% chance of failure in the window</span></div><p>A classifier scored against real breakdowns. New assets fall back to rules until they have history.</p></div>
          <div class="lab"><small>Step 3 · LLM</small><h4>Explain</h4><div class="io"><span class="in">score + top drivers + source records + schedule</span><span class="arr">↓</span><span class="out">“Hydraulic leaks on 4 of 7 days; needed for Thursday’s zero-float pour”</span></div><p>Writes the “why” and must cite the records behind it.</p></div>
        </div>
        <div class="cols-3" style="margin-top:14px">
          <div class="why"><b>Rejected</b>LLM-only prediction: fluent, uncalibrated, impossible to backtest.</div>
          <div class="why"><b>Deferred</b>Sensor programme: precise, but slow, expensive and covers few assets.</div>
          <div class="why"><b>Kept</b>Rules on hours and service intervals, as a baseline and for cold start.</div>
        </div>
      </div>
    </section>

    <section class="sec">
      <div class="wrap">
        {sec_head('04 — Alert design', 'An alert people <em>don’t ignore</em>',
                  'Plant managers had already learned to tune out systems that cry wolf. So the alert itself was the product. Each part of it answers an objection I heard in discovery.')}
        <div class="alertgrid"><div>{alert}</div><div class="annos">{anno}</div></div>
      </div>
    </section>

    <section class="sec sec--tint">
      <div class="wrap">
        {sec_head('05 — The threshold', 'Where to alert is <em>a business decision</em>, not a model setting',
                  'I set the threshold with operations by pricing each outcome, then capped alerts per site per week so precision couldn’t quietly erode.')}
        <div class="matrix">
          <div class="mx-h"></div><div class="mx-h">Asset fails</div><div class="mx-h">Asset is fine</div>
          <div class="mx-r">We alert</div><div class="mx good"><b>Caught</b><span>An inspection in planned downtime. Hours of work, no lost production.</span></div><div class="mx meh"><b>False alarm</b><span>One unneeded inspection. Cheap, but repeat it and trust is gone, hence the alert budget.</span></div>
          <div class="mx-r">We stay quiet</div><div class="mx bad"><b>Missed</b><span>A crew stands down, and a critical-path pour slips. The most expensive cell, so every miss is reviewed.</span></div><div class="mx good"><b>Quiet, correctly</b><span>Nothing happens, which is the point.</span></div>
        </div>
      </div>
    </section>

    <section class="sec">
      <div class="wrap">
        {sec_head('06 — Proving it', 'Backtest, shadow, then a few sites, <em>in that order</em>')}
        <ol class="road">
          <li><small>Step 1</small><b>Backtest</b><span>Replayed past diaries against known breakdowns: were they flagged, and how early?</span><em>exit: useful warning time on most failures</em></li>
          <li><small>Step 2</small><b>Shadow</b><span>Scored live but showed nothing, then compared with what actually broke.</span><em>exit: precision at the agreed threshold</em></li>
          <li><small>Step 3</small><b>Pilot sites</b><span>Alerts to plant managers, with the weekly budget on.</span><em>exit: action rate and “useful” feedback</em></li>
          <li class="last"><small>Step 4</small><b>All sites</b><span>Work orders flow into existing maintenance tools.</span><em>watch: critical-path downtime falling</em></li>
        </ol>
        {mtree('Unplanned plant downtime hours on critical-path work',
               'It measures the outcome the business pays for, not how accurate the model is.',
               [('Alert precision', 'true problems ÷ alerts'), ('Warning time', 'days before a stoppage'), ('Action rate', 'alerts that led to an inspection'), ('Extraction quality', 'on labelled diary notes')],
               [('Alerts per site per week', 'budget'), ('Missed critical failures', 'reviewed one by one'), ('Snoozes marked “not useful”', 'trust signal')])}
      </div>
    </section>

    <section class="sec sec--tint">
      <div class="wrap">
        {sec_head('07 — Looking back', 'What I’d do <em>differently</em>')}
        <div class="reflect">
          <div><i>1</i><h4>Collect outcome labels from day one</h4><p>The model is only as good as its record of what actually broke. I’d add a one-tap “what failed” field to the diary before building any model.</p></div>
          <div><i>2</i><h4>Let the alert budget vary by site</h4><p>Sites differ a lot in how noisy their diaries are. A single global cap was too blunt.</p></div>
          <div><i>3</i><h4>Start with the schedule link</h4><p>Ranking by critical-path impact was what made alerts feel smart. I’d have shipped that before improving the model.</p></div>
        </div>
      </div>
    </section>
'''

css = screens2.CSS + '''
.pm-hero { padding-top: clamp(40px, 6vw, 80px); }
.pm-kicker { font: 500 12px/1 var(--mono); color: var(--hue); text-transform: uppercase; letter-spacing: .08em; margin-bottom: 16px; display: flex; align-items: center; gap: 10px; }
.pm-kicker::before { content: ""; width: 8px; height: 8px; border-radius: 50%; background: var(--hue); box-shadow: 0 0 0 5px color-mix(in srgb, var(--hue) 22%, transparent); animation: blink 2s infinite; }
@keyframes blink { 50% { opacity: .35; } }
.h1 { font-family: var(--serif); font-weight: 400; font-size: clamp(42px, 6.6vw, 88px); line-height: .98; letter-spacing: -0.035em; max-width: 14ch; }
.h1 em { font-style: italic; color: var(--hue); }
.h2 { font-family: var(--serif); font-weight: 400; font-size: clamp(30px, 3.8vw, 46px); line-height: 1.05; letter-spacing: -0.03em; }
.replay { padding-top: 30px; }
.replay__top { display: flex; justify-content: space-between; align-items: flex-end; gap: 20px; flex-wrap: wrap; margin-bottom: 22px; }
.replay__ctl { display: flex; align-items: center; gap: 12px; font-size: 13px; }
.console2 { border-radius: 22px; border: 1px solid var(--line-2); background: #0e1013; color: #e9eaee; overflow: hidden; box-shadow: var(--shadow); --hue2: #4fd1c5; }
.chart { height: 260px; position: relative; padding: 22px 22px 0; }
.chart svg { width: 100%; height: 100%; overflow: visible; display: block; }
.days { display: grid; grid-template-columns: repeat(14, 1fr); gap: 4px; padding: 10px 22px 16px; border-bottom: 1px solid #23262e; }
.days button { all: unset; cursor: pointer; text-align: center; padding: 7px 0; border-radius: 8px; font: 500 11px/1.2 var(--mono); color: #8d929c; transition: background .2s, color .2s; position: relative; }
.days button b { display: block; font-size: 13px; color: #e9eaee; font-weight: 600; }
.days button:hover { background: #1b1e24; }
.days button.on { background: var(--hue2); color: #0b0c10; }
.days button.on b { color: #0b0c10; }
.days button[data-k]::after { content: ""; position: absolute; top: 3px; right: 6px; width: 6px; height: 6px; border-radius: 50%; }
.days button[data-k="sig"]::after { background: #f0a85a; }
.days button[data-k="alert"]::after { background: #ff6b63; }
.days button[data-k="act"]::after, .days button[data-k="win"]::after { background: #4fd1c5; }
.days button.on::after { background: #0b0c10 !important; }
.panel2 { display: grid; grid-template-columns: 170px 1.3fr 1fr 1.2fr; gap: 0; }
.panel2 > div { padding: 18px 20px; border-right: 1px solid #23262e; min-height: 140px; }
.panel2 > div:last-child { border-right: 0; }
.p2__day span { font: 500 12px/1 var(--mono); color: #8d929c; text-transform: uppercase; letter-spacing: .06em; }
.p2__day b { display: block; margin-top: 10px; font: 400 46px/1 var(--serif); letter-spacing: -0.03em; transition: color .3s; }
.p2__day small { color: #8d929c; font-size: 12px; }
.lbl { display: block; font: 500 10px/1 var(--mono); text-transform: uppercase; letter-spacing: .08em; color: #6d727d; margin-bottom: 10px; }
.quote { font: italic 400 17px/1.45 var(--serif); color: #e9eaee; }
.quote:empty::before { content: "No entry for this asset."; color: #6d727d; font-style: normal; font-family: var(--sans); font-size: 14px; }
.chips { display: flex; gap: 6px; flex-wrap: wrap; }
.chips span { padding: 4px 9px; border-radius: 999px; font: 500 11.5px/1.3 var(--mono); background: #2a2213; color: #f0a85a; border: 1px solid #4a3a1d; }
.chips:empty::before { content: "—"; color: #6d727d; }
#pEv { font-size: 14px; line-height: 1.55; color: #c9ccd3; }
.versus { display: grid; grid-template-columns: auto auto auto 1fr; gap: 18px; align-items: center; padding: 16px 22px; border-top: 1px solid #23262e; background: #121419; }
.versus b { font-size: 16px; }
.versus .lbl { margin-bottom: 4px; }
.vs { font: 500 11px/1 var(--mono); text-transform: uppercase; color: #ff6b63; padding: 5px 8px; border: 1px solid #5a2422; border-radius: 6px; }
.verdict2 { justify-self: end; font-size: 13.5px; color: var(--hue2); font-weight: 600; text-align: right; }

.labour { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px; }
.lab { padding: 22px; border-radius: 18px; border: 1px solid var(--line); background: var(--bg); position: relative; }
.lab--hot { border-color: color-mix(in srgb, var(--hue) 55%, var(--line)); box-shadow: 0 0 0 4px color-mix(in srgb, var(--hue) 10%, transparent); }
.lab small { font: 500 10.5px/1 var(--mono); text-transform: uppercase; letter-spacing: .08em; color: var(--hue); }
.lab h4 { margin: 8px 0 14px; font: 400 30px/1 var(--serif); }
.io { display: grid; gap: 6px; padding: 12px; border-radius: 12px; background: var(--surface); border: 1px solid var(--line); font: 500 12px/1.5 var(--mono); }
.io .in { color: var(--muted); }
.io .arr { color: var(--faint); text-align: center; }
.io .out { color: var(--text); }
.lab p { margin-top: 12px; font-size: 14px; color: var(--muted); line-height: 1.55; }

.alertgrid { display: grid; grid-template-columns: minmax(0, 1.1fr) minmax(0, 1fr); gap: 34px; align-items: start; }
.alertcard { box-shadow: var(--shadow); }
.callout-row { display: grid; grid-template-columns: 26px 1fr; gap: 10px; padding: 12px 0; border-top: 1px solid var(--a-line); font-size: 12.5px; line-height: 1.55; }
.callout-row:first-of-type { margin-top: 12px; }
.cnum { width: 24px; height: 24px; border-radius: 50%; display: grid; place-items: center; font: 700 11px/1 var(--mono); background: var(--hue); color: #0b0c10; flex: none; }
.annos { display: grid; gap: 12px; }
.anno { display: grid; grid-template-columns: 30px 1fr; gap: 12px; padding: 16px 18px; border-radius: 16px; border: 1px solid var(--line); background: var(--surface); }
.anno h4 { margin: 2px 0 4px; font-size: 16px; font-weight: 600; }
.anno p { font-size: 14px; line-height: 1.55; color: var(--muted); }

.matrix { display: grid; grid-template-columns: 150px 1fr 1fr; gap: 10px; }
.mx-h { font: 500 11px/1 var(--mono); text-transform: uppercase; letter-spacing: .08em; color: var(--faint); align-self: end; padding: 0 4px 4px; }
.mx-r { font-weight: 600; align-self: center; font-size: 15px; }
.mx { padding: 20px; border-radius: 16px; border: 1px solid var(--line); background: var(--bg); }
.mx b { display: block; font: 400 24px/1.1 var(--serif); margin-bottom: 8px; }
.mx span { font-size: 14px; color: var(--muted); line-height: 1.55; }
.mx.good b { color: var(--hue); }
.mx.bad { border-color: color-mix(in srgb, #ff6b63 50%, var(--line)); }
.mx.bad b { color: #ff6b63; }
.mx.meh b { color: var(--accent-3); }

.road { list-style: none; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); margin-bottom: 26px; }
.road li { position: relative; padding: 22px 18px 0 0; border-top: 3px solid var(--hue); }
.road li::before { content: ""; position: absolute; top: -9px; left: 0; width: 14px; height: 14px; border-radius: 50%; background: var(--bg); border: 3px solid var(--hue); }
.road small { font: 500 10.5px/1 var(--mono); text-transform: uppercase; letter-spacing: .08em; color: var(--hue); }
.road b { display: block; margin: 8px 0 6px; font-size: 17px; }
.road span { display: block; font-size: 14px; line-height: 1.55; color: var(--muted); }
.road em { display: block; margin-top: 10px; font: 500 12px/1.5 var(--mono); font-style: normal; }

@media (max-width: 1000px) {
  .panel2 { grid-template-columns: 1fr 1fr; }
  .panel2 > div:nth-child(2n) { border-right: 0; }
  .panel2 > div { border-bottom: 1px solid #23262e; min-height: 0; }
  .versus { grid-template-columns: 1fr auto 1fr; }
  .verdict2 { grid-column: 1 / -1; justify-self: start; text-align: left; }
  .labour, .alertgrid { grid-template-columns: 1fr; }
  .road { grid-template-columns: 1fr 1fr; row-gap: 26px; }
}
@media (max-width: 640px) {
  .chart { height: 190px; padding: 16px 10px 0; }
  .days { grid-template-columns: repeat(7, 1fr); padding: 10px; }
  .panel2 { grid-template-columns: 1fr; }
  .panel2 > div { border-right: 0; }
  .matrix { grid-template-columns: 1fr 1fr; }
  .mx-h:first-child { display: none; }
  .mx-r { grid-column: 1 / -1; margin-top: 8px; }
  .road { grid-template-columns: 1fr; }
}
'''

js = screens2.JS + '''
(function () {
  var D = ''' + data + ''';
  var chart = document.getElementById('chart'), daysEl = document.getElementById('days');
  var W = 1000, H = 220, pad = 8, TH = 0.65;
  function x(i) { return pad + i * (W - 2 * pad) / (D.length - 1); }
  function y(r) { return H - r * H; }
  var pts = D.map(function (d, i) { return x(i).toFixed(1) + ',' + y(d.r).toFixed(1); }).join(' ');
  var area = 'M' + x(0) + ',' + H + ' L' + pts.split(' ').join(' L') + ' L' + x(D.length - 1) + ',' + H + ' Z';
  var marks = D.map(function (d, i) {
    if (!d.k) return '';
    var c = d.k === 'sig' ? '#f0a85a' : d.k === 'alert' ? '#ff6b63' : '#4fd1c5';
    var lab = d.k === 'alert' ? 'ALERT' : d.k === 'win' ? 'POUR DONE' : d.k === 'act' && d.d === 11 ? 'REPAIRED' : '';
    return '<circle cx="' + x(i) + '" cy="' + y(d.r) + '" r="5" fill="' + c + '" stroke="#0e1013" stroke-width="2"/>' +
      (lab ? '<text x="' + x(i) + '" y="' + (y(d.r) - 14) + '" fill="' + c + '" font-size="11" font-family="JetBrains Mono, monospace" text-anchor="middle" font-weight="600">' + lab + '</text>' : '');
  }).join('');
  chart.innerHTML = '<svg viewBox="0 0 ' + W + ' ' + H + '" preserveAspectRatio="none">' +
    '<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4fd1c5" stop-opacity=".35"/><stop offset="1" stop-color="#4fd1c5" stop-opacity="0"/></linearGradient></defs>' +
    [0.25, 0.5, 0.75].map(function (g) { return '<line x1="0" x2="' + W + '" y1="' + y(g) + '" y2="' + y(g) + '" stroke="#23262e"/>'; }).join('') +
    '<line x1="0" x2="' + W + '" y1="' + y(TH) + '" y2="' + y(TH) + '" stroke="#ff6b63" stroke-dasharray="5 5" vector-effect="non-scaling-stroke"/>' +
    '<text x="' + (W - 4) + '" y="' + (y(TH) - 6) + '" fill="#ff6b63" font-size="11" font-family="JetBrains Mono, monospace" text-anchor="end">alert threshold 0.65</text>' +
    '<path d="' + area + '" fill="url(#g)"/>' +
    '<polyline points="' + pts + '" fill="none" stroke="#4fd1c5" stroke-width="2.5" vector-effect="non-scaling-stroke"/>' +
    '<line id="cursor" x1="0" x2="0" y1="0" y2="' + H + '" stroke="#e9eaee" stroke-opacity=".35"/>' + marks + '</svg>';
  daysEl.innerHTML = D.map(function (d, i) { return '<button data-i="' + i + '"' + (d.k ? ' data-k="' + d.k + '"' : '') + '><b>' + d.d + '</b>' + d.w + '</button>'; }).join('');
  var btns = daysEl.querySelectorAll('button'), cur = 8, timer = null;
  function color(r) { return r >= TH ? '#ff6b63' : r >= 0.4 ? '#f0a85a' : '#4fd1c5'; }
  function show(i) {
    cur = i; var d = D[i];
    btns.forEach(function (b, j) { b.classList.toggle('on', i === j); });
    document.getElementById('pDay').textContent = 'Day ' + d.d + ' · ' + d.w;
    var pr = document.getElementById('pRisk'); pr.textContent = d.r.toFixed(2); pr.style.color = color(d.r);
    document.getElementById('pNote').textContent = d.n ? '“' + d.n + '”' : '';
    document.getElementById('pSig').innerHTML = d.s.map(function (s) { return '<span>' + s + '</span>'; }).join('');
    document.getElementById('pEv').textContent = d.e || '—';
    var c = document.getElementById('cursor'); c.setAttribute('x1', x(i)); c.setAttribute('x2', x(i));
  }
  btns.forEach(function (b) { b.addEventListener('click', function () { stop(); show(+b.dataset.i); }); });
  var play = document.getElementById('play');
  function stop() { clearInterval(timer); timer = null; play.textContent = '▶ Play the 14 days'; }
  play.addEventListener('click', function () {
    if (timer) return stop();
    var i = 0; show(0); play.textContent = '❚❚ Pause';
    timer = setInterval(function () { i++; if (i >= D.length) return stop(); show(i); }, 1300);
  });
  show(8);
})();
'''

shell('predictive-maintenance', 'Predictive Maintenance Agent',
      'How I led a predictive maintenance agent that reads construction site diaries, scores failure risk for each asset and acts before plant breakdowns stop critical work.',
      '#4fd1c5', 'Laminar', '', body, css, js, hero=(screens2.approval_queue() if False else screens2.asset_board(), 'linear-gradient(135deg,#032b27 0%,#0f766e 52%,#5eead4 100%)'))
