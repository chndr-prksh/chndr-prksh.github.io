"""Agent Platform — told as a product tour (sticky screen) plus the trace of a single agent run."""
from lib import bar, table, mtree
from shell import shell, crumbs, sec_head, meta_line
from c1_platform import builder, policy, evals
import screens2

S = '../../'

# ---------- New screens ----------
def src(name, kind, recs, fresh, acl, st='ok', stl='Synced'):
    return f'<tr><td><b>{name}</b><br><span class="s-faint">{kind}</span></td><td>{recs}</td><td>{fresh}</td><td class="s-muted">{acl}</td><td><span class="s-pill {st} sdot">{stl}</span></td></tr>'

sources = f'''<div class="screen">{bar('Agent Studio › Data sources')}
  <div class="s-app"><div class="s-side"><div class="org"><i></i>Agent Studio</div><a>Agents</a><a>Tools</a><a class="on">Data sources</a><span class="grp">Governance</span><a>Policy Studio</a><a>Audit log</a><span class="grp">Quality</span><a>Evals</a><a>Monitoring</a></div>
  <div class="s-main">
    <div class="s-head"><div><h6>Data sources</h6><p>Everything agents can read, and under whose permissions</p></div><span class="s-btn pri">+ Connect</span></div>
    <table class="s-tbl"><thead><tr><th>Source</th><th>Records</th><th>Fresh</th><th>Access model</th><th>Status</th></tr></thead><tbody>
      {src('Site diaries', 'Shift Manager', '412k', '2 min', 'Project roles')}
      {src('Issues + photos', 'Issue Tracker', '96k · 310k img', '1 min', 'Project roles')}
      {src('Channels', 'Site chat', '1.2M msgs', 'live', 'Channel members')}
      {src('Schedules', 'Primavera P6', '38 programmes', '1 h', 'Project roles')}
      {src('Contracts', 'SharePoint', '6.4k docs', '6 h', 'SharePoint groups', 'warn', 'OCR 3% low')}
    </tbody></table>
    <div class="s-grid3" style="margin-top:10px">
      <div class="s-card s-kpi"><span class="s-lbl">Project graph</span><b>5 entity types</b><span class="s-faint">activity · asset · party · place · date</span></div>
      <div class="s-card s-kpi"><span class="s-lbl">Permission stamps</span><b>100%</b><span class="s-faint">of indexed records</span></div>
      <div class="s-card s-kpi"><span class="s-lbl">Residency</span><b>EU · UK · US</b><span class="s-faint">per tenant</span></div>
    </div>
  </div></div></div>'''

def fm(name, n, p, lvl='ok'):
    return f'<tr><td>{name}</td><td>{n}</td><td style="width:38%"><div class="s-row"><div class="s-bar-h" style="flex:1"><i class="{lvl}" style="width:{p}%"></i></div><b>{p}%</b></div></td></tr>'

gate = f'''<div class="screen">{bar('Agent Studio › Delay early-warning › Release gate')}
  <div class="s-app no-side"><div class="s-main">
    <div class="s-head"><div><h6>Release gate · v3</h6><p>Golden set: 120 cases written with the commercial team</p></div><span class="s-pill ok sdot">Ready to publish</span></div>
    <table class="s-tbl"><thead><tr><th>Failure mode checked</th><th>Cases</th><th>Pass rate</th></tr></thead><tbody>
      {fm('Every claim cites a real record', 120, 97)}
      {fm('Links the right schedule activity', 64, 89)}
      {fm('Picks the right action (or none)', 48, 88)}
      {fm('Respects policies', 30, 100)}
      {fm('Escalates when unsure', 22, 77, 'warn')}
    </tbody></table>
  </div>
  <div class="s-panel">
    <div class="s-card s-kpi"><span class="s-lbl">Overall</span><b>91%</b><span class="d up">bar ≥ 85%</span></div>
    <div class="s-card s-kpi"><span class="s-lbl">vs. main</span><b>+3.4</b><span class="s-faint">no regressions</span></div>
    <div class="s-card s-kpi"><span class="s-lbl">Judge ↔ experts</span><b>0.89</b><span class="s-faint">recalibrated weekly</span></div>
    <span class="s-btn pri" style="justify-content:center;margin-top:auto">Publish to 3 projects</span>
  </div></div></div>'''

# ---------- Section 1: asks → building blocks ----------
P = {'r': ('Read', '#2f5bea'), 'z': ('Reason', '#8b5cf6'), 'a': ('Act', '#d9822b'), 'p': ('Report', '#12805c')}
asks = [
    ('Commercial manager', '“Warn me when site events start eating into float.”', 'rzap'),
    ('Project director', '“Every Monday, a programme summary I can forward to the client.”', 'rzp'),
    ('Safety lead', '“Flag any safety observation that hasn’t been closed in 24 hours.”', 'rap'),
    ('Site engineer', '“Turn my rough notes into proper issues.”', 'rza'),
    ('Quantity surveyor', '“Pull every record about a variation into one place.”', 'rzp'),
    ('IT / security', '“Whatever you build, it can only see what the user can.”', 'r'),
    ('Planner', '“Tell me which activities are blocked by open RFIs.”', 'rzp'),
    ('Quality manager', '“Check new documents against our spec before they’re issued.”', 'rzap'),
]
notes = ''.join(f'<div class="ask reveal" style="--r:{(-1) ** i * (0.6 + (i % 3) * 0.5)}deg"><small>{who}</small><p>{q}</p><span class="dots">' +
                ''.join(f'<i style="background:{P[c][1]}" title="{P[c][0]}"></i>' for c in tags) + '</span></div>'
                for i, (who, q, tags) in enumerate(asks))
prims = ''.join(f'<div class="prim" style="--c:{c}"><b>{n}</b><span>{d}</span></div>' for n, c, d in [
    ('Read', '#2f5bea', 'from a set of project sources, as a specific person'),
    ('Reason', '#8b5cf6', 'link, summarise, decide; with citations'),
    ('Act', '#d9822b', 'in a tool, at a set autonomy level'),
    ('Report', '#12805c', 'to a person, with the evidence attached')])

# ---------- Section 2: tour ----------
steps = [
    ('connect', 'Connect', 'Data before agents',
     'Diaries, issues, chat, photos, schedules and documents flow into one project graph. Every record is stamped with who is allowed to see it, so agents inherit permissions instead of reinventing them.',
     'The first release looked less impressive in a demo. Every agent after it started from clean data that already carried its permissions.', sources),
    ('build', 'Build', 'Agents, composed rather than coded',
     'Trigger, read, reason, act, notify. The risky parts stay visible: every write step shows its autonomy level, the policies that apply and the gate it has to pass.',
     'Autonomy is set per tool, not per agent. Write tools default to “approve”, which means more settings, so I invested in safe defaults.', builder),
    ('govern', 'Govern', 'Customer rules, enforced at runtime',
     'Admins write policies in plain language. The platform compiles them into checks, tests them against examples, and runs them in shadow mode before they affect anyone.',
     'Shadow mode delays enforcement by a week, in exchange for admins trusting the rule because they saw what it would catch.', policy),
    ('evaluate', 'Evaluate', 'No agent ships without a gate',
     'Each agent has a golden set built with domain experts, scored by failure mode, and a judge calibrated against those experts. Publish stays locked until the agent clears the bar.',
     'Customers publish their first agent more slowly. A model swap can never quietly break an agent that was working.', gate),
    ('observe', 'Observe', 'Quality, cost and alerts in one place',
     'SLOs for grounding, task completion, latency and cost per task, with alerts per tenant that have an owner. Production failures go back into the golden sets every week.',
     'Cost per task is a product metric. It decided model routing and set the price of the AI tiers.', evals),
]
step_html = ''
stage_html = ''
for i, (sid, k, h, p, t, scr) in enumerate(steps):
    step_html += f'''<div class="step" data-i="{i}" id="tour-{sid}">
        <p class="step__k"><span>{i + 1:02d}</span>{k}</p><h3>{h}</h3><p class="step__p">{p}</p>
        <div class="why to"><b>Trade-off</b>{t}</div>
        <div class="step__screen">{scr}</div></div>'''
    stage_html += f'<div class="stage__item{" on" if i == 0 else ""}" data-i="{i}">{scr}</div>'
tabs = ''.join(f'<a href="#tour-{sid}" data-i="{i}"{" class=on" if i == 0 else ""}>{k}</a>' for i, (sid, k, *_) in enumerate(steps))

# ---------- Section 3: trace ----------
spans = [  # name, kind, start, dur, depth, note, cls
    ('run · delay-early-warning', 'agent', 0, 6.8, 0, 'Triggered by the 18:02 daily report on “Riverside Data Hall”', ''),
    ('retrieve · diaries', 'read', 0.1, 0.8, 1, 'Permission filter: 1,284 → 212 records this requester can see', 'gov'),
    ('retrieve · issues + photos', 'read', 0.1, 0.6, 1, 'Same filter; photos captioned at indexing time', ''),
    ('policy · pre-check', 'policy', 0.95, 0.1, 1, '3 policies evaluated · pass', 'gov'),
    ('llm · reason  [routed: large]', 'llm', 1.05, 3.1, 1, 'Complex: multi-activity linking, so the large model · $0.021', ''),
    ('grounding · check', 'guard', 4.2, 0.35, 1, '5 of 5 claims cite a retrieved record', 'gov'),
    ('tool · change_tracker.create_notice', 'tool', 4.6, 0.2, 1, 'Proposed, not executed: write tool, autonomy = approve', 'gov'),
    ('policy · post-check', 'policy', 4.82, 0.1, 1, 'Redacted 1 contract value: viewer is a subcontractor', 'gov'),
    ('confidence · 0.68 < 0.75', 'guard', 4.95, 0.1, 1, 'Below threshold, so escalate with evidence attached', 'gov'),
    ('approval · commercial manager', 'human', 5.1, 1.2, 1, 'Approved in the app 2h 14m later (time axis compressed)', 'human'),
    ('notify · commercial team', 'tool', 6.4, 0.3, 1, 'Early-warning notice issued, with 5 citations', ''),
]
T = 6.8
rows = ''
for n, kind, st, du, d, note, cls in spans:
    rows += f'''<div class="tr {cls}"><div class="tr__name" style="padding-left:{d * 16}px"><span class="k k--{kind}">{kind}</span>{n}</div>
      <div class="tr__bar"><i class="k--{kind}" style="left:{st / T * 100:.2f}%;width:{max(du / T * 100, 1.2):.2f}%"></i></div>
      <div class="tr__note">{note}</div></div>'''
trace = f'''<div class="trace reveal">
    <div class="trace__head"><span>Span</span><span class="axis"><b>0s</b><b>2s</b><b>4s</b><b>6s</b></span><span>What the platform did</span></div>
    {rows}
  </div>
  <div class="legend"><span><i style="border-color:var(--hue);background:color-mix(in srgb,var(--hue) 20%,transparent)"></i>Governance control fired</span><span><i style="border-style:dashed"></i>Human in the loop</span><span>Every row is written to the audit log.</span></div>'''

pillars = '''<div class="cols-3" style="margin-top:28px">
  <div class="tile"><small>Visibility</small><h4>Every run is a trace</h4><p>Retrievals, model calls, tool proposals, policy decisions and approvals, searchable per tenant and per agent.</p></div>
  <div class="tile"><small>Evaluation</small><h4>Every change is gated</h4><p>Golden sets plus a judge calibrated against experts. A prompt, model or retrieval change can’t ship if it’s worse.</p></div>
  <div class="tile"><small>Runtime control</small><h4>Every action is bounded</h4><p>Permission-aware reads, scoped tools, autonomy levels, policies and confidence escalation, all enforced while the agent runs.</p></div>
</div>'''

body = f'''
    <header class="sec hero-p">
      <div class="wrap">
        {crumbs('Laminar', 'Laminar · Flagship')}
        <h1 class="h1">Turning a project database into <em>a platform for agents</em></h1>
        <p class="sec-lede" style="max-width:58ch">100+ enterprises kept asking for “an agent that…”. Instead of building each one, I owned the platform that lets them build their own, safely, on their own project data.</p>
        {meta_line([('Role', 'Senior AI PM · end-to-end owner'), ('Scope', 'Data pipeline · builder · Policy Studio · governance · evals · monitoring'), ('Partners', 'Engineering, ML, design, security, solutions')])}
        <div class="big-nums"><div><b>$3M</b><span>incremental ARR from packaged AI tiers</span></div><div><b>&gt;80%</b><span>agent task completion</span></div><div><b>61→84%</b><span>AI answer acceptance</span></div><div><b>≈0</b><span>critical incidents across 100+ tenants</span></div></div>
        <p class="footnote">Results across Laminar’s AI portfolio, which runs on this platform. Screens are recreated with fictional data.</p>
      </div>
    </header>

    <section class="sec sec--tint">
      <div class="wrap">
        {sec_head('01 — The signal', 'A pile of requests turned out to be <em>four building blocks</em>',
                  'Every request sounded different. When I mapped what each one actually asked the system to do, they all broke down into the same four parts. The demand wasn’t for a hundred agents. It was for <strong>a way to compose them that a security team would approve</strong>.')}
        <div class="asks">
          <div class="asks__wall">{notes}</div>
          <div class="asks__arrow" aria-hidden="true">→</div>
          <div class="asks__prims">{prims}<p class="asks__q">“How might we let any enterprise build an agent on its own project data that its security team will approve, its people will trust, and we can measure?”</p></div>
        </div>
      </div>
    </section>

    <section class="sec tour" id="tour">
      <div class="wrap">
        {sec_head('02 — Product tour', 'Five layers, <em>each a product decision</em>', 'Scroll through the platform the way a customer admin meets it. Each layer exists because of something discovery showed us.')}
        <div class="tour__grid">
          <div class="tour__steps">{step_html}</div>
          <div class="tour__stage" aria-hidden="true"><div class="tour__tabs">{tabs}</div><div class="stage">{stage_html}</div></div>
        </div>
      </div>
    </section>

    <section class="sec sec--tint">
      <div class="wrap">
        {sec_head('03 — Anatomy of one run', 'What actually happens when <em>an agent acts</em>',
                  'Security reviewers didn’t want promises. They wanted to see a run. This is the trace of one “delay early-warning” run. Every highlighted row is a control I specified, firing at the moment it matters.')}
        {trace}
        <div class="shot scroll-x reveal">{screens2.approval_queue()}</div>
        <p class="shot__cap"><b>Where the escalation lands.</b> Low-confidence and high-impact actions wait here with their evidence and policy checks. Click a row, then Approve or Reject.</p>
        {pillars}
      </div>
    </section>

    <section class="sec">
      <div class="wrap">
        {sec_head('04 — The bet', 'Why a platform, and <em>not a hundred agents</em>')}
        {table(['Option', 'Why it was tempting', 'Why not (alone)', 'Call'], [
            ['Build agents for each customer', 'Fastest first win; strong demos', 'Doesn’t scale; every agent reopens security review', '<span class="v v--later">Design partners only</span>'],
            ['One chat assistant over all data', 'Simple; easy to ship', 'Can’t act; “good” is hard to measure', '<span class="v v--later">Kept as the entry point</span>'],
            ['Plug in a third-party agent builder', 'Fast UI', 'Data leaves our boundary; no tenant permissions or policies', '<span class="v v--no">Rejected</span>'],
            ['Platform: governed data + tools + builder + policies + evals', 'Compounds across every agent and tenant', 'Slowest to first value', '<span class="v v--go">The bet</span>']], pick=3)}
      </div>
    </section>

    <section class="sec sec--tint">
      <div class="wrap">
        {sec_head('05 — Road to $3M', 'Rolled out in stages, <em>each with an exit criterion</em>')}
        <ol class="road">
          <li><small>Phase 1</small><b>Design partners</b><span>We built the first agents by hand to find the shared building blocks.</span><em>exit: 4 building blocks cover most requests</em></li>
          <li><small>Phase 2</small><b>Private builder</b><span>Our solutions team built agents and customers used them. We hardened security.</span><em>exit: security review template approved</em></li>
          <li><small>Phase 3</small><b>Self-serve + Policy Studio</b><span>Customer admins build their own agents. Policies run in shadow mode first.</span><em>exit: &gt;80% completion, 0 critical incidents</em></li>
          <li class="last"><small>Phase 4</small><b>Packaged AI tiers</b><span>Priced on cost-per-task economics.</span><em>result: $3M incremental ARR</em></li>
        </ol>
        {mtree('Accepted agent outcomes per active tenant, per week',
               'An outcome counts when a user accepts it, or when an action completes without a rollback. It rewards value delivered, not usage.',
               [('Task completion rate', '&gt;80%'), ('Answer acceptance', '61% → 84%'), ('Agents published per tenant', 'breadth of adoption'), ('Weekly active builders', 'is it really self-serve?')],
               [('Critical incidents', 'near zero'), ('Policy violations reaching users', 'target 0'), ('p95 latency', 'per agent type'), ('Cost per task vs. tier price', 'margin')])}
      </div>
    </section>

    <section class="sec">
      <div class="wrap">
        {sec_head('06 — Looking back', 'What I’d do <em>differently</em>')}
        <div class="reflect">
          <div><i>1</i><h4>Show customers their evals sooner</h4><p>Trust rose fastest when an admin could see their own golden set pass. I’d put eval results in the product from the first beta.</p></div>
          <div><i>2</i><h4>Policies are product, not config</h4><p>The first rules were set up by our engineers. Moving them to plain language, owned by customers, made them safer and easier to sell.</p></div>
          <div><i>3</i><h4>Defaults beat options</h4><p>Most admins never change autonomy settings, so the defaults are the real policy. I’d spend even more design time on them.</p></div>
        </div>
      </div>
    </section>
'''

css = screens2.CSS + '''
.hero-p { padding-top: clamp(40px, 6vw, 80px); overflow: hidden; }
.hero-p::before { content: ""; position: absolute; width: 700px; height: 700px; right: -200px; top: -300px; border-radius: 50%; background: radial-gradient(closest-side, var(--hue), transparent); opacity: .16; filter: blur(30px); pointer-events: none; }
.h1 { font-family: var(--serif); font-weight: 400; font-size: clamp(42px, 6.6vw, 88px); line-height: .98; letter-spacing: -0.035em; max-width: 15ch; }
.h1 em { font-style: italic; color: var(--hue); }

.asks { display: grid; grid-template-columns: 1.3fr auto 1fr; gap: 26px; align-items: center; }
.asks__wall { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; }
.ask { padding: 14px 15px 12px; border-radius: 12px; background: var(--bg); border: 1px solid var(--line-2); transform: rotate(var(--r)); box-shadow: 0 12px 24px -18px rgba(0,0,0,.5); }
.ask.is-in { transform: rotate(var(--r)); }
.ask small { font: 500 10px/1 var(--mono); text-transform: uppercase; letter-spacing: .07em; color: var(--faint); }
.ask p { margin-top: 6px; font-size: 14px; line-height: 1.45; }
.ask .dots { display: flex; gap: 5px; margin-top: 10px; }
.ask .dots i { width: 9px; height: 9px; border-radius: 50%; }
.asks__arrow { font-size: 34px; color: var(--faint); }
.asks__prims { display: grid; gap: 10px; }
.prim { padding: 14px 16px; border-radius: 14px; border: 1px solid color-mix(in srgb, var(--c) 50%, var(--line)); background: color-mix(in srgb, var(--c) 9%, transparent); }
.prim b { display: flex; align-items: center; gap: 9px; font-size: 17px; }
.prim b::before { content: ""; width: 11px; height: 11px; border-radius: 50%; background: var(--c); }
.prim span { display: block; margin-top: 3px; font-size: 13.5px; color: var(--muted); }
.asks__q { margin-top: 8px; font: italic 400 19px/1.35 var(--serif); color: var(--text); }

.tour__grid > *, .asks > * { min-width: 0; }
.tour__grid { display: grid; grid-template-columns: minmax(0, .78fr) minmax(0, 1.4fr); gap: clamp(28px, 4vw, 56px); }
.step { min-height: 78vh; padding: 12vh 0; opacity: .35; transition: opacity .4s; }
.step:first-child { padding-top: 2vh; }
.step.on { opacity: 1; }
.step__k { display: flex; gap: 10px; align-items: center; font: 500 12px/1 var(--mono); text-transform: uppercase; letter-spacing: .07em; color: var(--hue); }
.step__k span { display: inline-grid; place-items: center; width: 26px; height: 26px; border-radius: 8px; background: color-mix(in srgb, var(--hue) 16%, transparent); }
.step h3 { margin-top: 14px; font: 400 clamp(26px, 2.6vw, 34px)/1.1 var(--serif); letter-spacing: -0.02em; }
.step__p { margin-top: 12px; font-size: 16px; line-height: 1.65; color: var(--muted); }
.step__screen { display: none; }
.tour__stage { position: sticky; top: 92px; align-self: start; height: calc(100vh - 120px); display: flex; flex-direction: column; gap: 12px; }
.tour__tabs { display: flex; gap: 4px; padding: 4px; border-radius: 999px; border: 1px solid var(--line); background: var(--surface); align-self: flex-start; }
.tour__tabs a { padding: 6px 12px; border-radius: 999px; font-size: 13px; color: var(--muted); transition: background .2s, color .2s; }
.tour__tabs a.on { background: var(--hue); color: #0b0c10; font-weight: 600; }
.stage { position: relative; flex: 1; }
.stage__item { position: absolute; inset: 0 auto auto 0; width: 820px; transform-origin: top left; transform: scale(var(--k, .8)) translateY(16px); opacity: 0; transition: opacity .45s, transform .6s cubic-bezier(.2,.7,.2,1); pointer-events: none; }
.stage__item.on { opacity: 1; transform: scale(var(--k, .8)); }

.trace { border: 1px solid var(--line); border-radius: 18px; overflow-x: auto; background: var(--bg); }
.trace__head, .tr { display: grid; grid-template-columns: 300px minmax(220px, 1fr) 330px; gap: 16px; align-items: center; padding: 10px 16px; min-width: 900px; }
.trace__head { font: 500 10.5px/1 var(--mono); text-transform: uppercase; letter-spacing: .07em; color: var(--faint); border-bottom: 1px solid var(--line); background: var(--surface); }
.axis { display: flex; justify-content: space-between; }
.axis b { font-weight: 500; }
.tr { border-bottom: 1px solid var(--line); font-size: 13px; }
.tr:last-child { border-bottom: 0; }
.tr__name { font-family: var(--mono); font-size: 12px; display: flex; align-items: center; gap: 8px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.tr__bar { position: relative; height: 14px; border-radius: 4px; background: repeating-linear-gradient(90deg, var(--line) 0 1px, transparent 1px 25%); }
.tr__bar i { position: absolute; top: 2px; bottom: 2px; border-radius: 3px; opacity: .85; }
.tr__note { color: var(--muted); font-size: 12.5px; line-height: 1.4; }
.tr.gov { background: color-mix(in srgb, var(--hue) 7%, transparent); }
.tr.gov .tr__note { color: var(--text); }
.tr.human { background: repeating-linear-gradient(135deg, transparent 0 8px, color-mix(in srgb, var(--accent-3) 6%, transparent) 8px 16px); }
.k { font: 600 9.5px/1 var(--mono); text-transform: uppercase; letter-spacing: .05em; padding: 3px 6px; border-radius: 5px; color: #fff; flex: none; }
.k--agent { background: #5b6170; } .k--read { background: #2f5bea; } .k--policy { background: #8b7bff; } .k--llm { background: #a855f7; }
.k--guard { background: #0f9f8f; } .k--tool { background: #d9822b; } .k--human { background: #c4302b; }

.road { list-style: none; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 0; margin-bottom: 26px; counter-reset: r; }
.road li { position: relative; padding: 22px 18px 0 0; border-top: 3px solid var(--hue); }
.road li.last { border-top-style: double; border-top-width: 5px; }
.road li::before { content: ""; position: absolute; top: -9px; left: 0; width: 14px; height: 14px; border-radius: 50%; background: var(--bg-2); border: 3px solid var(--hue); }
.road small { font: 500 10.5px/1 var(--mono); text-transform: uppercase; letter-spacing: .08em; color: var(--hue); }
.road b { display: block; margin: 8px 0 6px; font-size: 17px; }
.road span { display: block; font-size: 14px; line-height: 1.55; color: var(--muted); }
.road em { display: block; margin-top: 10px; font: 500 12px/1.5 var(--mono); font-style: normal; color: var(--text); }

@media (max-width: 1000px) {
  .asks { grid-template-columns: 1fr; }
  .asks__arrow { transform: rotate(90deg); justify-self: center; }
  .tour__grid { grid-template-columns: 1fr; }
  .tour__stage { display: none; }
  .step { min-height: 0; padding: 26px 0 34px; opacity: 1; border-bottom: 1px solid var(--line); }
  .step__screen { display: block; margin: 18px calc(-1 * var(--pad)) 0; padding: 0 var(--pad) 12px; overflow-x: auto; }
  .step__screen .screen { min-width: 780px; box-shadow: none; }
  .road { grid-template-columns: 1fr 1fr; row-gap: 26px; }
}
@media (max-width: 600px) { .asks__wall { grid-template-columns: 1fr; } .road { grid-template-columns: 1fr; } }
'''

js = screens2.JS + '''
(function () {
  var stage = document.querySelector('.stage');
  if (!stage) return;
  var items = stage.querySelectorAll('.stage__item');
  var tabs = document.querySelectorAll('.tour__tabs a');
  var steps = document.querySelectorAll('.step');
  function fit() {
    var w = stage.clientWidth, h = stage.clientHeight;
    items.forEach(function (it) {
      var k = Math.min(w / 820, h / it.firstElementChild.offsetHeight, 1);
      it.style.setProperty('--k', k.toFixed(3));
    });
  }
  function set(i) {
    items.forEach(function (it, j) { it.classList.toggle('on', i === j); });
    tabs.forEach(function (t, j) { t.classList.toggle('on', i === j); });
    steps.forEach(function (s, j) { s.classList.toggle('on', i === j); });
  }
  fit(); window.addEventListener('resize', fit); window.addEventListener('load', fit);
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) set(+e.target.dataset.i); });
    }, { rootMargin: '-45% 0px -50% 0px' });
    steps.forEach(function (s) { io.observe(s); });
  }
  set(0);
})();
'''

shell('agent-platform', 'Enterprise AI Agent Platform',
      'How I led a 0→1 platform that lets 100+ enterprises build purpose-built AI agents on their own project data: data pipeline, agent builder, Policy Studio, governance and evals.',
      '#8b7bff', 'Laminar', '', body, css, js, hero=(builder, 'linear-gradient(135deg,#2a1470 0%,#5b3fd6 48%,#a58bff 100%)'))
