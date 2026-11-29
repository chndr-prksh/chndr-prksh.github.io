"""Trinkerr feed — told as a ranking lab (try the ranker yourself) plus experiment readouts."""
import json
from lib import mtree
from shell import shell, crumbs, sec_head, meta_line
from c5_trinkerr import feed as feed_phone
import screens2

POSTS = [
    dict(id='A', who='StockGuru99', rep=.15, txt='🚀 INFY to 2000 by Friday!! Load up NOW before it’s too late', age=3, click=.92, mean=.18, hide=.35, watch=1, tip=1, tick='INFY'),
    dict(id='B', who='Ankit K.', rep=.92, txt='Bank Nifty holding the 20-DMA for a third session. Thread with levels I’m watching 👇', age=4, click=.5, mean=.72, hide=.03, watch=1, tip=0, tick='BANKNIFTY'),
    dict(id='C', who='Riya S.', rep=.74, txt='Q3 recap for IT majors: margins better than expected, guidance cautious. My notes on INFY.', age=14, click=.42, mean=.6, hide=.04, watch=1, tip=0, tick='INFY'),
    dict(id='D', who='TraderTom', rep=.4, txt='Good morning traders ☕ Who’s ready for the open?', age=1, click=.36, mean=.08, hide=.12, watch=0, tip=0, tick=''),
    dict(id='E', who='Meera P.', rep=.88, txt='How I size option positions: a 6-part thread on risk per trade', age=95, click=.33, mean=.68, hide=.02, watch=0, tip=0, tick=''),
    dict(id='F', who='Ankit K.', rep=.92, txt='TATAMOTORS demerger: what changes for the EV business, in 5 charts', age=34, click=.45, mean=.63, hide=.03, watch=1, tip=0, tick='TATAMOTORS'),
]

readouts = [
    ('Ranked feed vs. chronological', 'Multi-objective scorer + diversity and freshness re-rank', [('DAU session duration', 15), ('Platform retention', 12)], 'Long-term holdout kept on to separate retention from novelty.'),
    ('Creator reputation &amp; incentives', 'Reputation from saves and discussion; recognition for creators', [('Creator participation', 31)], 'Reputation feeds the ranker, so good analysis earns reach.'),
    ('Iterative UX', 'Media previews and nested threads', [('Engagement (likes, reposts, replies)', 22)], 'Small UX changes, tested continuously in cross-functional sprints.'),
]
def readout(title, change, ms, note):
    rows = ''.join(f'''<div class="ro-m"><span>{m}</span>
        <div class="ro-bars"><div><em>Control</em><i style="width:{100 / (100 + d) * 100:.1f}%"></i><b>100</b></div><div class="t"><em>Treatment</em><i style="width:100%"></i><b>+{d}%</b></div></div></div>''' for m, d in ms)
    return f'<article class="ro reveal"><header><span class="ro-tag">A/B test</span><span class="ro-ship">Shipped</span></header><h4>{title}</h4><p class="ro-ch">{change}</p>{rows}<p class="ro-note">{note}</p></article>'
ros = ''.join(readout(*r) for r in readouts)

stages = [
    ('Candidates', 'Followed creators, watchlist tickers, similar traders, trending in market hours.'),
    ('Filters', 'Spam, blocked users, and the unverified-tip policy: some posts are never eligible for a boost.'),
    ('Score', 'Weighted meaningful engagement + reputation + watchlist match + freshness − hide/report.'),
    ('Re-rank', 'Diversity per creator and ticker, so one account can’t take over the feed.'),
    ('Explain', 'Every post carries its reason and a one-tap “show less”.'),
]
sc = ''.join(f'<div class="scs"><span>{i + 1}</span><b>{h}</b><p>{p}</p></div>' for i, (h, p) in enumerate(stages))

body = f'''
    <header class="sec f-hero">
      <div class="wrap f-hero__grid">
        <div>
          {crumbs('Trinkerr', 'Trinkerr · Fintech, Series A')}
          <h1 class="h1">Ranking a trading feed for <em>value</em>, not just clicks</h1>
          <p class="sec-lede">Trinkerr was a social network for 1M+ traders. As it grew, the chronological feed buried the best analysis under noise. I led the move to a personalized feed, which in finance means deciding what to <strong>never</strong> boost.</p>
          {meta_line([('Role', 'Technical PM · feed &amp; creators'), ('Company', 'Trinkerr · Accel-backed, Series A'), ('Worked with', 'Data science, engineering, design, compliance')])}
          <div class="big-nums"><div><b>+15%</b><span>DAU session duration</span></div><div><b>+12%</b><span>retention</span></div><div><b>+31%</b><span>creator participation</span></div><div><b>+22%</b><span>engagement</span></div></div>
        </div>
      </div>
    </header>

    <section class="sec sec--tint">
      <div class="wrap">
        {sec_head('01 — Before the feed', 'First the network, <em>then the ranking problem</em>')}
        <div class="pre">
          <div><b>100+</b><span>customer interviews, plus competitive and regulatory research, to shape the product</span></div>
          <div><b>Beta</b><span>to check product-market fit before full rollout</span></div>
          <div><b>Growth</b><span>exposed the next problem: activity isn’t the same as quality</span></div>
        </div>
        <div class="cols-2" style="margin-top:16px">
          <div class="why"><b>What broke</b>During market hours, the most active posters dominated a chronological feed and good analysis sank within minutes.</div>
          <div class="why to"><b>The trap</b>Optimising for clicks would lift engagement fast and amplify “hot tips”: bad for users, and a regulatory risk.</div>
        </div>
      </div>
    </section>

    <section class="sec" id="lab">
      <div class="wrap">
        {sec_head('02 — Ranking lab', 'Try ranking <em>Priya’s</em> feed',
                  'Six posts are waiting. Switch between three ranking strategies, then move the weights yourself. Watch what rises: it’s the debate we had, in sixty seconds.')}
        <div class="lab">
          <aside class="persona">
            <div class="pa"><span class="av">P</span><div><b>Priya</b><small>Swing trader · 2 years on Trinkerr</small></div></div>
            <dl><dt>Watchlist</dt><dd>BANKNIFTY · INFY · TATAMOTORS</dd><dt>Behaviour</dt><dd>Saves analysis threads, rarely likes, hides hype</dd><dt>Opens the app</dt><dd>9:10 am, before market open</dd></dl>
            <div class="modes" role="tablist">
              <button class="pill-btn" data-m="chrono">Chronological</button>
              <button class="pill-btn" data-m="clicks">Clicks only</button>
              <button class="pill-btn on" data-m="ours">Our ranker</button>
            </div>
            <div class="weights" id="weights">
              <label>Meaningful engagement<input type="range" min="0" max="2" step=".1" value="1.2" data-w="mean"><output></output></label>
              <label>Creator reputation<input type="range" min="0" max="2" step=".1" value="0.8" data-w="rep"><output></output></label>
              <label>Watchlist match<input type="range" min="0" max="2" step=".1" value="0.6" data-w="watch"><output></output></label>
              <label>Freshness<input type="range" min="0" max="2" step=".1" value="0.5" data-w="fresh"><output></output></label>
              <label class="neg">Hype / unverified-tip penalty<input type="range" min="0" max="2" step=".1" value="1.5" data-w="tip"><output></output></label>
              <label class="chk"><input type="checkbox" checked data-w="div"> Diversity: one creator can’t take two top spots</label>
            </div>
          </aside>
          <div class="board">
            <p class="board__cap" id="cap"></p>
            <ol class="ranked" id="ranked"></ol>
          </div>
        </div>
        <p class="footnote">Simplified for illustration: fictional posts and weights. The real ranker was learned with data science, but the trade-offs are these.</p>
      </div>
    </section>

    <section class="sec sec--tint">
      <div class="wrap">
        {sec_head('03 — System card', 'How the feed is assembled', 'Explained the way ranking teams explain their feeds to users: stages, signals and what each stage is for.')}
        <div class="stages">{sc}</div>
        <div class="signals">
          <div><h5 class="pos">Counts for</h5><ul><li>Saves</li><li>Replies and threads</li><li>Long reading time</li><li>New follows from a post</li><li>Watchlist ticker match</li></ul></div>
          <div><h5 class="negh">Counts against</h5><ul><li>Hides and “show less”</li><li>Reports</li><li>Quick bounce after opening</li><li>Same creator, back to back</li></ul></div>
          <div><h5 class="never">Never boosted</h5><ul><li>Unverified price targets</li><li>“Buy now” pump language</li><li>Posts flagged by the compliance policy</li></ul><p>Compliance helped write this column, and it made the ranker better, not just safer.</p></div>
        </div>
      </div>
    </section>

    <section class="sec">
      <div class="wrap">
        {sec_head('04 — The creator side', 'Give creators a reason to post <em>quality</em>')}
        <div class="side-by reveal">{screens2.creator_phone()}
          <div><p><b>Reputation, not likes.</b> A creator’s score comes from how often peers save and discuss their analysis. That score feeds the ranker, so good analysis earns reach.</p>
          <p><b>Feedback creators can act on.</b> Insights show what drove reach, nudging toward threads and analysis rather than hot takes.</p>
          <p><b>Result:</b> <span style="color:var(--hue)">+31% creator participation</span>. Switch Week and Month to explore.</p></div>
        </div>
      </div>
    </section>

    <section class="sec sec--tint">
      <div class="wrap">
        {sec_head('05 — Experiment readouts', 'What we tested, <em>and what moved</em>', 'Each test had a pre-registered primary metric and guardrails (hide rate, report rate, creator concentration).')}
        <div class="ros">{ros}</div>
        {mtree('Weekly retained traders who engage meaningfully',
               'It ties the feed to whether traders come back and find value, not just whether they scroll.',
               [('Session duration', '+15%'), ('Meaningful engagement rate', 'replies, saves, follows'), ('Active creators', '+31%'), ('Retention', '+12%')],
               [('Hide and report rate', 'must not rise'), ('Share of feed from the top 1% of creators', 'concentration'), ('Policy-flagged posts in feed', 'target 0')])}
      </div>
    </section>

    <section class="sec">
      <div class="wrap">
        {sec_head('06 — Looking back', 'What I’d do <em>differently</em>')}
        <div class="reflect">
          <div><i>1</i><h4>Long-term holdout from day one</h4><p>Early wins looked bigger because of novelty. A holdout from the first test would have saved several debates.</p></div>
          <div><i>2</i><h4>Compliance in the objective, early</h4><p>Their view of what must never be boosted improved the ranker, not just its safety.</p></div>
          <div><i>3</i><h4>Readable weights first</h4><p>Starting with a scorer the team could reason about made the move to a learned ranker faster, not slower.</p></div>
        </div>
      </div>
    </section>
'''

css = screens2.CSS + '''
.f-hero { padding-top: clamp(40px, 6vw, 80px); }
.f-hero__grid { display: block; }
.f-hero__phone { transform: rotate(3deg); }
.h1 { font-family: var(--serif); font-weight: 400; font-size: clamp(40px, 6vw, 80px); line-height: 1; letter-spacing: -0.035em; max-width: 15ch; }
.h1 em { font-style: italic; color: var(--hue); }
.pre { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); border: 1px solid var(--line); border-radius: 18px; overflow: hidden; }
.pre div { padding: 22px; border-right: 1px solid var(--line); background: var(--bg); }
.pre div:last-child { border-right: 0; }
.pre b { display: block; font: 400 34px/1 var(--serif); color: var(--hue); }
.pre span { display: block; margin-top: 8px; font-size: 14.5px; color: var(--muted); line-height: 1.5; }

.lab { display: grid; grid-template-columns: 320px minmax(0, 1fr); gap: 22px; align-items: start; }
.persona { position: sticky; top: 92px; padding: 20px; border-radius: 20px; border: 1px solid var(--line); background: var(--surface); }
.pa { display: flex; gap: 12px; align-items: center; }
.av { width: 44px; height: 44px; border-radius: 50%; display: grid; place-items: center; background: var(--hue); color: #0b0c10; font-weight: 700; font-size: 18px; }
.pa b { display: block; font-size: 17px; }
.pa small { color: var(--muted); font-size: 13px; }
.persona dl { margin: 16px 0; display: grid; gap: 4px; font-size: 13.5px; }
.persona dt { font: 500 10px/1 var(--mono); text-transform: uppercase; letter-spacing: .08em; color: var(--faint); margin-top: 8px; }
.persona dd { margin: 0; }
.modes { display: flex; flex-wrap: wrap; gap: 6px; padding-top: 14px; border-top: 1px solid var(--line); }
.modes .pill-btn { padding: 7px 12px; font-size: 13px; }
.weights { margin-top: 16px; display: grid; gap: 12px; transition: opacity .3s; }
.weights.off { opacity: .35; pointer-events: none; }
.weights label { display: grid; grid-template-columns: 1fr 34px; gap: 4px 10px; font-size: 13px; color: var(--muted); }
.weights input[type=range] { grid-column: 1; accent-color: var(--hue); width: 100%; }
.weights output { grid-row: 1 / 3; grid-column: 2; align-self: end; font: 600 12px/1 var(--mono); color: var(--text); text-align: right; }
.weights .neg input { accent-color: #ff6b63; }
.weights .chk { display: flex; gap: 8px; align-items: center; color: var(--text); }
.weights .chk input { accent-color: var(--hue); }
.board__cap { font-size: 14.5px; color: var(--muted); min-height: 2.6em; margin-bottom: 10px; }
.board__cap b { color: var(--text); }
.ranked { position: relative; list-style: none; padding: 0; margin: 0; }
.post { position: absolute; left: 0; right: 0; display: grid; grid-template-columns: 34px minmax(0, 1fr) 150px; gap: 14px; align-items: center; padding: 14px 16px; border-radius: 16px; border: 1px solid var(--line); background: var(--bg); transition: transform .6s cubic-bezier(.2,.7,.2,1), border-color .3s, opacity .3s; }
.post .rk { font: 400 26px/1 var(--serif); color: var(--faint); text-align: center; }
.post.top .rk { color: var(--hue); }
.post .who { font-size: 12.5px; font-weight: 600; display: flex; gap: 8px; align-items: center; flex-wrap: wrap; }
.post .who span { font-weight: 400; color: var(--faint); }
.post .tg { font: 600 9.5px/1 var(--mono); padding: 3px 6px; border-radius: 5px; text-transform: uppercase; letter-spacing: .04em; }
.tg.w { background: color-mix(in srgb, var(--hue) 18%, transparent); color: var(--hue); }
.tg.t { background: color-mix(in srgb, #ff6b63 18%, transparent); color: #ff6b63; }
.post p { margin-top: 4px; font-size: 14px; line-height: 1.4; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.post .sc { font: 500 11px/1.3 var(--mono); color: var(--faint); text-align: right; }
.post .sc .lb { white-space: nowrap; }
.post .sc b { display: block; font-size: 18px; color: var(--text); }
.post .bar { height: 5px; border-radius: 5px; background: var(--line); margin-top: 6px; overflow: hidden; }
.post .bar i { display: block; height: 100%; background: var(--hue); transition: width .6s; }
.post.tip { border-color: color-mix(in srgb, #ff6b63 45%, var(--line)); }
.post.top { border-color: color-mix(in srgb, var(--hue) 55%, var(--line)); }

.stages { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 10px; counter-reset: s; }
.scs { position: relative; padding: 18px; border-radius: 16px; border: 1px solid var(--line); background: var(--bg); }
.scs:not(:last-child)::after { content: "→"; position: absolute; right: -10px; top: 22px; transform: translateX(50%); color: var(--faint); z-index: 1; }
.scs span { font: 600 11px/1 var(--mono); color: var(--hue); }
.scs b { display: block; margin: 8px 0 6px; font-size: 16px; }
.scs p { font-size: 13.5px; color: var(--muted); line-height: 1.5; }
.signals { margin-top: 16px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px; }
.signals > div { padding: 20px; border-radius: 16px; border: 1px solid var(--line); background: var(--bg); }
.signals h5 { margin: 0 0 12px; font: 600 11px/1 var(--mono); text-transform: uppercase; letter-spacing: .08em; }
.signals .pos { color: var(--hue); } .signals .negh { color: var(--accent-3); } .signals .never { color: #ff6b63; }
.signals ul { display: grid; gap: 7px; }
.signals li { font-size: 14.5px; padding-left: 16px; position: relative; }
.signals li::before { content: "·"; position: absolute; left: 4px; color: var(--faint); }
.signals p { margin-top: 12px; font-size: 13px; color: var(--muted); }

.ros { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px; margin-bottom: 24px; }
.ro { padding: 22px; border-radius: 18px; border: 1px solid var(--line); background: var(--surface); display: flex; flex-direction: column; gap: 10px; }
.ro header { display: flex; justify-content: space-between; }
.ro-tag { font: 500 10.5px/1 var(--mono); text-transform: uppercase; letter-spacing: .08em; color: var(--faint); }
.ro-ship { font: 600 10.5px/1 var(--mono); text-transform: uppercase; padding: 4px 8px; border-radius: 6px; background: color-mix(in srgb, var(--hue) 18%, transparent); color: var(--hue); }
.ro h4 { margin: 4px 0 0; font: 400 22px/1.15 var(--serif); }
.ro-ch { font-size: 13.5px; color: var(--muted); }
.ro-m { padding-top: 10px; border-top: 1px solid var(--line); }
.ro-m > span { font-size: 13px; font-weight: 600; }
.ro-bars { display: grid; gap: 6px; margin-top: 8px; }
.ro-bars > div { display: grid; grid-template-columns: 72px 1fr 50px; gap: 8px; align-items: center; }
.ro-bars em { font: 500 10.5px/1 var(--mono); font-style: normal; color: var(--faint); text-transform: uppercase; }
.ro-bars i { height: 10px; border-radius: 4px; background: var(--line-2); }
.ro-bars .t i { background: var(--hue); }
.ro-bars b { font: 600 13px/1 var(--mono); text-align: right; }
.ro-bars .t b { color: var(--hue); }
.ro-note { margin-top: auto; font-size: 13px; color: var(--muted); }

@media (max-width: 1000px) {
  .f-hero__grid { grid-template-columns: 1fr; }
  .f-hero__phone { justify-self: center; transform: none; }
  .lab { grid-template-columns: 1fr; }
  .persona { position: static; }
  .stages { grid-template-columns: 1fr 1fr; }
  .scs::after { display: none; }
  .signals, .ros, .pre { grid-template-columns: 1fr; }
  .pre div { border-right: 0; border-bottom: 1px solid var(--line); }
}
@media (max-width: 640px) {
  .post { grid-template-columns: 26px minmax(0, 1fr); gap: 10px; }
  .post .sc { grid-column: 2; text-align: left; display: flex; gap: 10px; align-items: center; }
  .post .sc b { display: inline; font-size: 14px; }
  .post .bar { flex: 1; margin: 0; }
  .stages { grid-template-columns: 1fr; }
}
'''

js = screens2.JS + '''
(function () {
  var P = ''' + json.dumps(POSTS) + ''';
  var list = document.getElementById('ranked'), cap = document.getElementById('cap');
  var W = {}, mode = 'ours';
  var CAP = {
    chrono: '<b>Chronological:</b> “Good morning” and a pump post win because they’re newest. The best analysis is buried.',
    clicks: '<b>Clicks only:</b> the hype post wins. Engagement goes up this week, and trust and compliance go down.',
    ours: '<b>Our ranker:</b> useful analysis on Priya’s watchlist rises, the tip sinks, and diversity keeps one creator from taking both top spots.'
  };
  P.forEach(function (p) {
    var li = document.createElement('li'); li.className = 'post' + (p.tip ? ' tip' : ''); li.dataset.id = p.id;
    li.innerHTML = '<span class="rk"></span><div><div class="who">' + p.who + ' <span>· ' + (p.age < 60 ? p.age + 'm' : Math.round(p.age / 60) + 'h') + '</span>' +
      (p.watch ? '<span class="tg w">' + p.tick + '</span>' : '') + (p.tip ? '<span class="tg t">unverified tip</span>' : '') +
      '</div><p>' + p.txt + '</p></div><div class="sc"><span class="lb">score</span><b>0</b><div class="bar"><i></i></div></div>';
    list.appendChild(li);
  });
  var items = list.querySelectorAll('.post');
  function score(p) {
    if (mode === 'chrono') return 1 / (1 + p.age / 10);
    if (mode === 'clicks') return p.click;
    return W.mean * p.mean + W.rep * p.rep * 0.6 + W.watch * p.watch * 0.4 + W.fresh * Math.exp(-p.age / 45) * 0.6 - W.tip * p.tip * 0.7 - p.hide * 0.8;
  }
  function render() {
    var s = P.map(function (p) { return { p: p, s: score(p) }; }).sort(function (a, b) { return b.s - a.s; });
    if (mode === 'ours' && W.div) {
      for (var i = 1; i < s.length; i++) if (s[i].p.who === s[i - 1].p.who && i + 1 < s.length) { var t = s[i]; t.moved = true; s[i] = s[i + 1]; s[i + 1] = t; }
    }
    var max = Math.max.apply(null, s.map(function (x) { return x.s; })), min = Math.min.apply(null, s.map(function (x) { return x.s; }));
    items.forEach(function (el) { el.style.height = 'auto'; });
    var mh = Math.max.apply(null, Array.prototype.map.call(items, function (el) { return el.offsetHeight; }));
    items.forEach(function (el) { el.style.height = mh + 'px'; });
    var h = mh + 10;
    s.forEach(function (x, r) {
      var el = list.querySelector('[data-id="' + x.p.id + '"]');
      el.style.transform = 'translateY(' + r * h + 'px)';
      el.querySelector('.rk').textContent = r + 1;
      el.classList.toggle('top', r === 0);
      el.querySelector('.lb').textContent = x.moved ? '↓ diversity' : 'score';
      el.querySelector('.sc b').textContent = x.s.toFixed(2);
      el.querySelector('.bar i').style.width = ((x.s - min) / ((max - min) || 1) * 90 + 10).toFixed(0) + '%';
    });
    list.style.height = (h * P.length) + 'px';
    cap.innerHTML = CAP[mode];
  }
  var ws = document.getElementById('weights');
  ws.querySelectorAll('[data-w]').forEach(function (inp) {
    function read() {
      W[inp.dataset.w] = inp.type === 'checkbox' ? inp.checked : parseFloat(inp.value);
      var o = inp.parentElement.querySelector('output'); if (o) o.textContent = parseFloat(inp.value).toFixed(1);
    }
    read(); inp.addEventListener('input', function () { read(); render(); });
  });
  document.querySelectorAll('.modes button').forEach(function (b) {
    b.addEventListener('click', function () {
      mode = b.dataset.m;
      document.querySelectorAll('.modes button').forEach(function (x) { x.classList.toggle('on', x === b); });
      ws.classList.toggle('off', mode !== 'ours');
      render();
    });
  });
  window.addEventListener('resize', render);
  render();
})();
'''

shell('trinkerr-feed', 'Personalized Feed',
      'How I moved Trinkerr, a social network for 1M+ traders, from a chronological to a personalized feed: +15% session duration, +12% retention, +31% creator participation.',
      '#ffb347', 'Trinkerr', '', body, css, js, hero=('<div class="phone-pair">' + feed_phone + screens2.creator_phone() + '</div>', 'linear-gradient(135deg,#3b1206 0%,#d97706 55%,#fcd34d 100%)'))
