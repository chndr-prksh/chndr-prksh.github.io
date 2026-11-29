from lib import *

ev = lambda kind, cls, t: f'<span class="s-pill {cls}" style="font-weight:600">{kind}</span> <span class="s-muted">{t}</span>'
workspace = f'''<div class="screen">{bar('Claims › Riverside Data Hall, Phase 2 › EOT-07 Late steel delivery, Level 3')}
  <div class="s-app wide-side">
    <div class="s-main" style="grid-column:1 / 3;padding-right:14px">
      <div class="s-head"><div><h6>EOT-07 · Late structural steel delivery, Level 3</h6><p>Delay window: 03 Mar to 21 Mar · Activities: L3 steel erection, L3 deck pour</p></div>
        <div style="display:flex;gap:6px"><span class="s-pill warn sdot">Draft · needs review</span><span class="s-btn">Export evidence pack</span></div></div>
      <div style="display:grid;grid-template-columns:230px minmax(0,1fr);gap:12px">
        <div class="s-card" style="padding:10px"><span class="s-lbl">Chronology · 14 events</span>
          <div style="display:grid;gap:9px;font-size:11px">
            <div><b>03 Mar</b><br>{ev('Diary', 'brand', 'Steel not delivered; crane stood down 6h')}</div>
            <div><b>04 Mar</b><br>{ev('Channel', 'brand', 'Supplier confirms new date 11 Mar')}</div>
            <div><b>05 Mar</b><br>{ev('Issue', 'warn', 'ISS-214 L3 erection blocked')}</div>
            <div><b>06 Mar</b><br>{ev('Photo', 'brand', 'Empty laydown area, gridline C')}</div>
            <div><b>11 Mar</b><br>{ev('Diary', 'brand', 'Partial delivery, 40% of members')}</div>
            <div style="opacity:.55"><b>14–16 Mar</b><br><span class="s-pill bad">No record</span></div>
            <div><b>21 Mar</b><br>{ev('Diary', 'brand', 'Erection complete; deck pour rescheduled')}</div>
          </div></div>
        <div class="s-card"><span class="s-lbl">Narrative draft · every fact cited</span>
          <p style="font-size:12px;line-height:1.65">On 3 March, the planned delivery of Level 3 structural steel did not arrive, and the tower crane was stood down for six hours <span class="s-cite">D-0303</span>. The supplier confirmed a revised date of 11 March the next day <span class="s-cite">CH-118</span>. Steel erection on Level 3, a critical-path activity, was recorded as blocked <span class="s-cite">ISS-214</span>, and site photos show the laydown area empty <span class="s-cite">PH-0306</span>.</p>
          <p style="font-size:12px;line-height:1.65;margin-top:8px">A partial delivery of about 40% of members arrived on 11 March <span class="s-cite">D-0311</span>. <span class="s-hl">Work between 14 and 16 March is not covered by any record.</span> Erection was completed on 21 March, and the deck pour was rescheduled <span class="s-cite">D-0321</span> <span class="s-cite">P6-L3-140</span>.</p>
          <div class="s-row" style="margin-top:10px;padding-top:8px;border-top:1px solid var(--a-line)"><span class="s-faint">2 sentences removed: no supporting record</span><span class="s-btn ghost">Show removed</span></div>
        </div>
      </div>
    </div>
    <div class="s-panel">
      <span class="s-lbl">Evidence strength</span>
      <div><div class="s-row"><span>Cause</span><b style="color:var(--a-ok)">Strong</b></div><div class="s-bar-h" style="margin-top:4px"><i class="ok" style="width:88%"></i></div></div>
      <div><div class="s-row"><span>Critical-path effect</span><b style="color:var(--a-ok)">Strong</b></div><div class="s-bar-h" style="margin-top:4px"><i class="ok" style="width:80%"></i></div></div>
      <div><div class="s-row"><span>Duration</span><b style="color:var(--a-warn)">Gap</b></div><div class="s-bar-h" style="margin-top:4px"><i class="warn" style="width:52%"></i></div></div>
      <span class="s-lbl" style="margin-top:6px">Gaps to close</span>
      <div class="s-card"><b>14–16 Mar: no diary entries</b><p class="s-faint" style="margin-top:3px">Ask the site manager for daily reports or gate logs.</p><span class="s-btn" style="margin-top:7px">Request from site</span></div>
      <div class="s-card"><b>Supplier notice not on file</b><p class="s-faint" style="margin-top:3px">Referenced in CH-118 but not uploaded.</p></div>
      <p class="s-faint" style="margin-top:auto;font-size:10.5px">The agent assembles evidence. The commercial team decides entitlement and signs off.</p>
    </div>
  </div></div>'''

arch = '<div class="flow">' + row([
    node('Site diaries', 'labour, plant, stand-downs', small='Contemporaneous records'),
    node('Issues', 'blockers with timestamps'),
    node('Channels', 'site chat, supplier messages'),
    node('Photos', 'time and location from metadata'),
    node('Schedule', 'baseline vs. actual')]) + row([
    node('Event extractor', 'turns each record into dated events', small='Agents'),
    node('Linker', 'events → activities, parties, locations', 'hot'),
    node('Chronology builder', 'one ordered, de-duplicated timeline'),
    node('Narrative drafter', 'cite every fact or drop it', 'hot'),
    node('Gap finder', 'weak or missing evidence', 'hot')], chain=True) + row([
    node('Commercial reviewer', 'edits, decides position, signs off', 'human', small='People decide'),
    node('Evidence pack', 'chronological PDF with every source attached'),
    node('Feedback', 'reviewer edits become eval cases')]) + '</div>'

C = dict(
    slug='claims-agent', company='Laminar', crumb='Laminar · Shape', hue='#ff9e6b',
    title='Claims Agent',
    desc='How I led an AI agent that turns a construction project’s daily records into a cited claim chronology, and shows reviewers where the evidence is thin.',
    h1='From scattered site records to <em>a defensible claim</em>',
    dek='On construction projects, money is won or lost in claims, and claims are won on evidence. I led a multi-agent system that builds a dated, cited chronology from a project’s own daily records. It drafts the narrative and shows the commercial team where the proof is thin while there’s still time to fix it.',
    meta=[('Role', 'Senior AI PM · 0→1 owner'), ('Users', 'Commercial managers, quantity surveyors, project directors'),
          ('Inputs', 'Diaries, issues, chat, photos, schedules, letters'), ('Approach', 'Multimodal RAG · multi-agent · cite-or-drop · LLM-as-judge')],
    outcomes=[('Every fact cited', 'Facts without a source record are removed, not softened', True), ('Gaps up front', 'Weak evidence flagged while it can still be collected', True),
              ('People decide', 'The agent assembles evidence; the commercial team owns the position', True), ('Evidence pack', 'Chronological PDF with every source attached', True)],
    chapters=[
        ('tldr', 'In short', 'The short version', tldr(
            'Preparing a delay or variation claim meant someone digging through diaries, photos, chat and letters to work out what happened and when. It came late, it was expensive, and the one record that mattered was often missing.',
            'An agent that drafts the chronology and narrative from records made at the time. It never states a fact it can’t cite, and it surfaces gaps instead of hiding them.',
            'Commercial teams start from a cited draft instead of a blank page, and see weak spots while there’s still time to close them. A person makes every entitlement call.')),

        ('context', 'Context', 'Why claims, and why us', prose(
            '<p class="lead">Shape’s core promise is that site work leaves a record. Daily diaries, issues, chat and photos become a searchable history of the project.</p>',
            '<p>That history is exactly what a claim needs, but it was stored for the people who run the site, not for the people who argue a claim. Commercial teams still rebuilt the story by hand. We already held the evidence. The product gap was <strong>turning records into an argument</strong>, and doing it in a way a dispute would hold up against.</p>') +
            reframe('“Can AI write our claims?”', 'Show me the strongest true story my records support, and exactly where it’s weak.')),

        ('discovery', 'Discovery', 'What commercial teams taught me', prose(
            '<p>I sat with commercial managers and quantity surveyors while they prepared claims, and went back through how past claims had been put together. Four insights set the design:</p>') +
            insights([
                ('Claims are a timeline problem before a writing problem', 'The hard work is linking each event to the schedule activity it affected and to who caused it. Once that’s done, the prose is easy.', 'Build the chronology first; generate the narrative from it.'),
                ('An uncited sentence is a liability', 'In a dispute, a made-up fact does more damage than a missing one. One bad citation undermines the whole document.', 'Hard rule: cite every fact or drop it. Uncited statements are removed, not softened.'),
                ('The most valuable output is what’s missing', 'Reviewers wanted to know where evidence was thin while the site could still produce it.', 'A gaps panel became a headline feature, not an afterthought.'),
                ('Commercial teams own the argument', 'They didn’t want AI deciding entitlement or tone. That’s judgment and strategy.', 'The agent assembles and drafts. People decide and sign.'),
            ])),

        ('bet', 'Options &amp; the bet', 'Why a pipeline of agents, not one big prompt', table(
            ['Option', 'Upside', 'Downside', 'Call'], [
                ['Chat with project records', 'Already existed; flexible', 'No timeline or cause and effect; nothing to audit', '<span class="v v--no">Not enough</span>'],
                ['Fill in a claim template', 'Predictable', 'Can’t reason across photos, chat and schedules', '<span class="v v--no">Rejected</span>'],
                ['One long-context model pass', 'Simple to build', 'Weak citations, high cost, doesn’t scale to a full project history', '<span class="v v--no">Rejected</span>'],
                ['Specialised agents: extract → link → timeline → draft → find gaps', 'Each step can be tested; citations are enforced', 'More parts to run', '<span class="v v--go">The bet</span>'],
            ], pick=3) +
            decisions([
                ('Precision', 'Precision over recall for facts', 'The drafter can only state what a linked record supports, and a separate check confirms each citation backs up its sentence.', 'Shorter first drafts. Reviewers add rather than delete, which they preferred.'),
                ('Multimodal', 'Photos count as evidence', 'Photos are captioned by a vision model and dated from their metadata, so “the laydown area was empty on 6 March” can be proven.', 'Higher processing cost, so we only process photos inside the delay window.'),
                ('Autonomy', 'The agent never submits', 'It produces an editable draft and an evidence pack. The position, tone and submission belong to people.', 'Less “magic” in a demo, but far more trust from the people accountable.'),
            ])),

        ('system', 'The system', 'How it works', fig(arch, 1, 'Five specialised steps. The linker, drafter and gap finder (highlighted) carry most of the quality risk, so each has its own evals.')),

        ('design', 'Design', 'The claim workspace', prose(
            '<p>Reviewers need three views at once: <strong>what happened</strong> (the timeline), <strong>the argument</strong> (the cited narrative) and <strong>how strong it is</strong> (evidence and gaps). Each citation opens its source. Sentences the agent removed stay visible on request, so nothing is hidden.</p>') +
            fig(workspace, 2, 'Claim workspace (recreated, fictional project). The 14–16 March gap is flagged and can be requested from site in one click.')),

        ('quality', 'Quality', 'How we knew it was right', evalstack([
            ('Golden chronologies', 'Built with commercial experts: the right events, in the right order, linked to the right activities.', 'before release'),
            ('Citation support', 'Does the cited record actually support the sentence? Checked by rules plus a calibrated judge.', 'every draft'),
            ('Gap recall', 'Did the agent flag the gaps an expert would flag?', 'eval suite'),
            ('Reviewer edits', 'What reviewers change is labelled and added back to the golden set.', 'production'),
        ]) + mtree('Evidence packs accepted by reviewers with only light edits',
                   'It counts value the commercial team actually used, not drafts generated.',
                   [('Time to first cited draft', 'from a blank page to a draft'), ('Citation support rate', 'cited sentence ↔ source'), ('Gap recall vs. experts', 'missed gaps are costly'), ('Reviewer edit distance', 'how much was rewritten')],
                   [('Unsupported statements in exported packs', 'target 0'), ('Wrong event-to-activity links', 'blocks release'), ('Reviewer override rate', 'trust signal')])),

        ('launch', 'Rollout', 'Proved on past claims before live ones', phases([
            ('Step 1', 'Shadow on closed claims', 'Ran the agent on claims already settled and compared it with what experts had built.', 'timeline matches expert version'),
            ('Step 2', 'Assist on live projects', 'Commercial teams used drafts alongside their usual process.', 'zero unsupported facts exported'),
            ('Step 3', 'Gap alerts while work is live', 'Flagged weak evidence while the project was still running, not after.', 'reviewers act on flagged gaps'),
        ])),

        ('impact', 'Impact', 'What changed for commercial teams', ba(
            ['A claim is triggered', 'Someone searches diaries, chat, photos and email by hand', 'Someone writes the narrative from memory and notes', 'Gaps surface during the dispute, when it’s too late'],
            ['A claim is triggered and the agent builds a dated, linked timeline', 'Every sentence in the draft is cited, with sources one click away', 'Gaps are flagged and requested from site straight away', 'A person sets the position and exports an evidence pack']) +
            prose('<p>This approach (strict citations, visible gaps, a person signing off) became the template for other high-stakes agents on the platform.</p>')),

        ('reflect', 'Reflections', 'What I’d do differently', learn([
            ('Start gap alerts earlier in the project, not at claim time', 'The biggest value was prevention: prompting the site to record things while they were happening. I’d make that the first release.'),
            ('Give citation checking its own owner', 'It’s the step everything depends on. I’d staff it like its own product, with its own targets.'),
        ])),
    ])

if __name__ == "__main__":
    page(C)
