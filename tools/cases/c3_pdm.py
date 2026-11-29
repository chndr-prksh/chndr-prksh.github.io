from lib import *

def asset(name, kind, risk, lvl, driver, nxt, sel=False):
    color = {'bad': 'bad', 'warn': 'warn', 'ok': 'ok'}[lvl]
    label = {'bad': 'High', 'warn': 'Watch', 'ok': 'Low'}[lvl]
    return f'''<tr{' class="sel"' if sel else ''}><td><b>{name}</b><br><span class="s-faint">{kind}</span></td>
      <td style="min-width:90px"><div class="s-row"><span class="s-pill {color}">{label}</span><b>{risk}</b></div><div class="s-bar-h" style="margin-top:4px"><i class="{color}" style="width:{int(float(risk) * 100)}%"></i></div></td>
      <td class="s-muted">{driver}</td><td>{nxt}</td></tr>'''

board = f'''<div class="screen">{bar('Plant &amp; equipment › Asset health › Riverside Data Hall')}
  <div class="s-app wide-side">
    <div class="s-main" style="grid-column:1 / 3">
      <div class="s-head"><div><h6>Asset health</h6><p>46 assets · updated from today’s diaries 07:40</p></div>
        <div class="s-seg"><span class="on">Critical path</span><span>All assets</span></div></div>
      <div class="s-grid4">
        <div class="s-card s-kpi"><span class="s-lbl">At risk</span><b>3</b><span class="s-faint">on critical path</span></div>
        <div class="s-card s-kpi"><span class="s-lbl">Alert budget</span><b>4 / 6</b><span class="s-faint">this week, this site</span></div>
        <div class="s-card s-kpi"><span class="s-lbl">Signals read</span><b>212</b><span class="s-faint">diary notes, 7 days</span></div>
        <div class="s-card s-kpi"><span class="s-lbl">Avg. warning time</span><b>5.1 d</b><span class="s-faint">before a stoppage</span></div>
      </div>
      <table class="s-tbl" style="margin-top:10px"><thead><tr><th>Asset</th><th>Risk</th><th>Why</th><th>Next critical use</th></tr></thead><tbody>
        {asset('TC-02', 'Tower crane', '0.72', 'bad', '3 hydraulic stoppages in 9 days', 'L6 slab pour · Thu', True)}
        {asset('GEN-04', 'Generator 500 kVA', '0.58', 'warn', 'Hours 22% over plan; overdue service', 'Commissioning · Mon')}
        {asset('HP-11', 'Concrete pump', '0.41', 'warn', 'Line blockage noted twice', 'L6 slab pour · Thu')}
        {asset('MEWP-07', 'Scissor lift', '0.12', 'ok', 'No signals', 'Fit-out · daily')}
      </tbody></table>
    </div>
    <div class="s-panel">
      <div class="s-row"><b style="font-size:13px">TC-02 · Tower crane</b><span class="s-pill bad sdot">0.72</span></div>
      <span class="s-lbl" style="margin-top:4px">Why it’s flagged</span>
      <div style="display:grid;gap:7px;font-size:11.5px">
        <div>Hydraulic slowness noted on 3 of the last 9 days <span class="s-cite">D-1102</span><span class="s-cite">D-1106</span><span class="s-cite">D-1109</span></div>
        <div>Operating hours 18% above plan <span class="s-cite">SM-hrs</span></div>
        <div>Last service 61 days ago (interval 45) <span class="s-cite">MNT-88</span></div>
      </div>
      <div class="s-card" style="background:var(--a-warn-soft);border-color:transparent"><span class="s-lbl">Impact if it fails</span><b>Level 6 slab pour on Thursday</b><p class="s-muted" style="margin-top:2px">On the critical path, with 0 days of float.</p></div>
      <span class="s-lbl">Recommended</span>
      <div class="s-card">Inspect the hydraulics <b>before Wed 16:00</b>, during the planned crane downtime.</div>
      <div style="display:flex;gap:6px;margin-top:auto"><span class="s-btn pri">Draft work order</span><span class="s-btn">Snooze…</span></div>
      <p class="s-faint" style="font-size:10.5px">The work order goes to the maintenance system after approval. A snooze reason is used as training feedback.</p>
    </div>
  </div></div>'''

arch = '<div class="flow">' + row([
    node('Daily diaries', '“crane slow, hydraulic leak”', small='Signals we already had'),
    node('Shift hours', 'labour and plant hours'),
    node('Downtime logs', 'stand-downs with reasons'),
    node('Maintenance records', 'services, faults'),
    node('Schedule', 'critical path and float')]) + row([
    node('Signal extractor', 'LLM turns free text into typed events: asset, component, symptom', 'hot', small='Pipeline'),
    node('Feature store', 'counts, trends and service intervals per asset'),
    node('Risk model', 'calibrated classifier, with rule-based fallback for new assets', 'hot'),
    node('Priority', 'risk × schedule impact, within a weekly alert budget', 'hot')], chain=True) + row([
    node('Explainer', 'LLM writes the “why”, citing the source records', small='Output'),
    node('Planner / plant manager', 'approves, snoozes with a reason', 'human'),
    node('Work order', 'drafted into the maintenance system')]) + '</div>'

C = dict(
    slug='predictive-maintenance', company='Laminar', crumb='Laminar · Shape', hue='#4fd1c5',
    title='Predictive Maintenance Agent',
    desc='How I led a predictive maintenance agent that reads construction site diaries, scores failure risk for each asset and acts before plant breakdowns stop critical work.',
    h1='Catching plant failures <em>before</em> they stop the job',
    dek='When a tower crane or generator breaks down, a whole crew stands still, and if it’s on the critical path, so does the programme. The warning signs were already in our daily reports. I led an agent that reads them, scores failure risk for each asset, ranks that risk by schedule impact and drafts the work order before the breakdown.',
    meta=[('Role', 'Senior AI PM · 0→1 owner'), ('Users', 'Plant managers, site managers, planners'),
          ('Inputs', 'Diaries, shift hours, downtime, maintenance records, schedule'), ('Approach', 'LLM signal extraction · calibrated risk model · LLM explanations')],
    outcomes=[('Risk × schedule', 'Ranked by what a failure would stop, not just its likelihood', True), ('Alert budget', 'A cap per site per week keeps alerts trustworthy', True),
              ('Explains itself', 'Every alert cites the diary notes behind it', True), ('Human approves', 'Work orders are drafted, never sent automatically', True)],
    chapters=[
        ('tldr', 'In short', 'The short version', tldr(
            'Plant failures caused unplanned stand-downs. Only a few assets had sensors, so maintenance ran on fixed intervals and gut feel.',
            'Use the daily reports as sensors. An LLM turns free-text notes into signals, a calibrated model scores risk, and alerts are ranked by what each failure would stop on the schedule.',
            'Planners get a short list of at-risk assets, each with its reasons, the work it would stop and a drafted work order to approve.')),

        ('context', 'Context', 'The sensor nobody had counted', prose(
            '<p class="lead">Few machines on a construction site report telemetry, but nearly every day someone writes something like “crane stood down 40 min, hydraulic leak”.</p>',
            '<p>Those notes lived in daily diaries as free text. Nobody looked at them together, and nobody connected them to the schedule. A pattern like three hydraulic complaints in nine days, on a crane needed for Thursday’s pour, was invisible until the crane stopped.</p>') +
            reframe('“Can we predict equipment failures?”', 'Can we warn the right person early enough to act, about the failures that would actually stop critical work?')),

        ('discovery', 'Discovery', 'Four insights that shaped the design', insights([
            ('The best sensor is the site diary', 'Telemetry covered only a few assets. Text notes covered nearly all of them, every day.', 'Extract signals from text and photos first. Ask for sensors later.'),
            ('Failures don’t all matter equally', 'A pump failing on non-critical work is noise. The same failure the day before a slab pour is a crisis.', 'Rank by risk × schedule impact, using float from the programme.'),
            ('Alert fatigue kills adoption', 'Plant managers had already learned to ignore systems that cry wolf.', 'Prioritise precision, cap alerts per site per week, and make every alert explain itself.'),
            ('Maintenance lives in another system', 'Teams already had maintenance tools and wouldn’t switch to a new one.', 'Draft the work order into their existing tools. Don’t build a maintenance system.'),
        ])),

        ('bet', 'Options &amp; the bet', 'LLMs explain, models predict', table(
            ['Option', 'Upside', 'Downside', 'Call'], [
                ['Rules on hours and service intervals', 'Simple, easy to explain', 'Misses the warnings in free text', '<span class="v v--later">Baseline + fallback</span>'],
                ['Sensor programme', 'Precise data', 'Slow, expensive, covers few assets', '<span class="v v--later">Later</span>'],
                ['Ask an LLM to “predict failure”', 'Fluent, fast to demo', 'Not calibrated; not a forecaster', '<span class="v v--no">Rejected</span>'],
                ['Hybrid: LLM extraction → calibrated model → LLM explanation', 'Uses every note; risk is measurable', 'Needs labelled outcomes', '<span class="v v--go">The bet</span>'],
            ], pick=3) +
            decisions([
                ('Model choice', 'Each part does what it’s good at', 'LLMs read messy text and write explanations. A calibrated classifier produces the risk score. That keeps the score testable against real breakdowns.', 'Two systems to maintain instead of one prompt, but the numbers mean something.'),
                ('Threshold', 'Set with operations, on cost', 'A missed failure can stop a crew. A false alarm costs an inspection. I set the alert threshold with plant managers based on that difference in cost.', 'More false alarms than a pure-precision setting, capped by the weekly alert budget.'),
                ('Cold start', 'New assets get rules first', 'Until an asset has enough history, it uses rules on service intervals plus averages from similar assets, and says so in the alert.', 'Less precise at first, but useful from day one.'),
            ])),

        ('system', 'The system', 'How it works', fig(arch, 1, 'Signals come from records the site already keeps. The highlighted steps hold the product decisions: what counts as a signal, how risk is calibrated, and how priority is set.')),

        ('design', 'Design', 'The asset health board', prose(
            '<p>The board answers three questions in order: <strong>what’s at risk</strong>, <strong>why</strong> (with citations) and <strong>what it would stop</strong>. The main action drafts a work order. A snooze asks for a reason, and that reason becomes training data.</p>') +
            fig(board, 2, 'Asset health board (recreated, fictional data). TC-02 is ranked first because of the work it would stop: a zero-float slab pour.')),

        ('quality', 'Quality', 'Proving it before trusting it', evalstack([
            ('Backtest', 'Replay past diaries and check: did we flag the assets that later failed, and how early?', 'before pilot'),
            ('Extraction accuracy', 'A labelled set of diary notes: right asset, component and symptom.', 'every model change'),
            ('Explanation faithfulness', 'Does every “why” trace back to a real record? Checked by a calibrated judge plus rules.', 'every alert'),
            ('Alert feedback', 'Useful, not useful and snooze reasons from plant managers.', 'production'),
        ]) + mtree('Unplanned plant downtime hours on critical-path work',
                   'It measures the outcome the business pays for, not how accurate the model is.',
                   [('Alert precision', 'true problems ÷ alerts'), ('Warning time', 'days before a stoppage'), ('Action rate', 'alerts that led to an inspection'), ('Extraction quality', 'on labelled diary notes')],
                   [('Alerts per site per week', 'budget'), ('Missed critical failures', 'reviewed one by one'), ('Snoozes marked “not useful”', 'trust signal')])),

        ('launch', 'Rollout', 'Shadow first, then a few sites', phases([
            ('Step 1', 'Backtest', 'Replayed past diaries against known breakdowns.', 'useful warning time on most failures'),
            ('Step 2', 'Shadow mode', 'Scored live but showed nothing, then compared against what actually broke.', 'precision at the agreed threshold'),
            ('Step 3', 'Pilot sites', 'Showed alerts to plant managers with the weekly budget on.', 'action rate and “useful” feedback'),
            ('Step 4', 'All sites', 'Turned on for every site, with work orders flowing into existing systems.', 'falling critical-path downtime'),
        ])),

        ('impact', 'Impact', 'What changed on site', ba(
            ['Service on fixed intervals', 'Warning signs buried in diary notes', 'A breakdown stops a crew and someone escalates', 'Downtime found when reviewing the programme'],
            ['Daily notes become signals for every asset', 'Risk is ranked by what it would stop on the schedule', 'An alert with reasons arrives days ahead', 'The work order is drafted, approved and planned into downtime'])),

        ('reflect', 'Reflections', 'What I’d do differently', learn([
            ('Start collecting outcome labels on day one', 'The model is only as good as its record of what actually failed. I’d add a one-tap “what broke” field to the diary before building any model.'),
            ('Let the alert budget be adjusted per site', 'Sites differ a lot in noise. A single global cap was too blunt.'),
        ])),
    ])

if __name__ == "__main__":
    page(C)
