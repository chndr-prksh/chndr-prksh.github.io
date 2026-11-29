"""Claims agent — told as a case file: numbered exhibits with PM notes in the margin."""
from lib import table, mtree
from shell import shell, crumbs, meta_line
from c2_claims import workspace, arch
import screens2


def exhibit(letter, title, body, note_h, note_p, wide=False):
    return f'''<section class="ex reveal{" ex--wide" if wide else ""}" data-toc="{letter} · {title}">
        <div class="ex__main"><p class="ex__k">Exhibit {letter}</p><h2>{title}</h2>{body}</div>
        <aside class="ex__note"><span>PM note</span><h4>{note_h}</h4><p>{note_p}</p></aside>
      </section>'''


collage = '''<div class="collage">
  <div class="cl cl--diary" style="--r:-3deg"><small>Site diary · 03 Mar</small><p>Steel for L3 not delivered. TC-02 stood down 6 h. Erectors re-deployed to L2 snagging.</p></div>
  <div class="cl cl--chat" style="--r:2deg"><small>Site chat · 04 Mar 08:12</small><p class="bub">Supplier says new date is the 11th 🙄</p><p class="bub me">Can you get that in writing?</p></div>
  <div class="cl cl--photo" style="--r:-1.5deg"><div class="ph"><span>IMG_4471.jpg</span></div><small>06 Mar 07:58 · gridline C · laydown area</small></div>
  <div class="cl cl--issue" style="--r:2.5deg"><small>Issue ISS-214</small><b>L3 steel erection blocked</b><span class="st">Open · 05 Mar</span></div>
  <div class="cl cl--sched" style="--r:-2deg"><small>Programme · P6</small><div class="gantt"><i class="pl" style="left:10%;width:35%"></i><i class="ac" style="left:10%;width:62%"></i></div><span>L3 steel erection: planned vs. actual</span></div>
  <div class="cl cl--mail" style="--r:1.5deg"><small>Email · 12 Mar</small><p><b>Re: partial delivery</b><br>About 40% of members arrived; balance TBC.</p></div>
</div>'''

chrono = '''<ol class="tl">
  <li><time>03 Mar</time><p>Planned L3 steel delivery doesn’t arrive; crane stood down for 6 hours.</p><div class="srcs"><span class="src">Diary D-0303</span></div></li>
  <li><time>04 Mar</time><p>Supplier confirms a revised date of 11 March.</p><div class="srcs"><span class="src">Chat CH-118</span></div></li>
  <li><time>05 Mar</time><p>L3 erection, a critical-path activity, logged as blocked.</p><div class="srcs"><span class="src">Issue ISS-214</span><span class="src">P6 L3-140</span></div></li>
  <li><time>06 Mar</time><p>Laydown area at gridline C photographed empty.</p><div class="srcs"><span class="src">Photo PH-0306</span></div></li>
  <li><time>11 Mar</time><p>Partial delivery: about 40% of members.</p><div class="srcs"><span class="src">Diary D-0311</span><span class="src">Email E-0312</span></div></li>
  <li class="gap"><time>14–16 Mar</time><p><b>No record of what happened.</b> Flagged so the commercial team can ask site for daily reports or gate logs, now, while they still exist.</p><div class="srcs"><span class="src miss">Gap</span></div></li>
  <li><time>21 Mar</time><p>Erection complete; deck pour rescheduled.</p><div class="srcs"><span class="src">Diary D-0321</span><span class="src">P6 L3-150</span></div></li>
</ol>'''

rule = '''<div class="draft">
  <p class="ok">On 3 March, the planned delivery of Level 3 structural steel did not arrive, and the tower crane was stood down for six hours. <sup>D-0303</sup></p>
  <p class="ok">Steel erection on Level 3, a critical-path activity, was recorded as blocked from 5 March. <sup>ISS-214</sup> <sup>P6 L3-140</sup></p>
  <p class="cut"><s>The supplier’s delay was caused by a shortage at the mill.</s><span>Removed: no record supports this. Plausible isn’t the same as proven.</span></p>
  <p class="ok">A partial delivery of about 40% of members arrived on 11 March. <sup>D-0311</sup> <sup>E-0312</sup></p>
</div>'''

body = f'''
    <header class="sec c-hero">
      <div class="wrap">
        {crumbs('Laminar', 'Laminar')}
        <div class="cover reveal">
          <div class="cover__top"><span>Case file</span><span>EOT-07 · Riverside Data Hall, Phase 2</span><span class="stamp">Evidence-backed</span></div>
          <h1>From scattered site records to <em>a defensible claim</em></h1>
          <p>In construction, money is won or lost in claims, and claims are won on evidence. I led a multi-agent system that builds a dated, cited chronology from a project’s own records, drafts the narrative, and shows where the proof is thin while there’s still time to fix it.</p>
          <div class="cover__foot">
            <div><small>Prepared by</small>Claims Agent</div><div><small>Reviewed and signed by</small>Commercial team</div><div><small>Product owner</small>Chandra Prakash, Senior AI PM</div>
          </div>
        </div>
        {meta_line([('Users', 'Commercial managers, quantity surveyors, project directors'), ('Inputs', 'Diaries, issues, chat, photos, schedules, letters'), ('Approach', 'Multimodal RAG · multi-agent · cite-or-drop · LLM-as-judge')])}
      </div>
    </header>

    <div class="wrap brief">
      {exhibit('A', 'The evidence, as it really lives',
               '<p class="lede2">Everything a claim needs already existed on the platform, scattered across six formats and stored for running the site, not for arguing a claim. Commercial teams rebuilt the story by hand, weeks later.</p>' + collage,
               'A timeline problem before a writing problem', 'Sitting with commercial managers showed me the hard part wasn’t the prose. It was linking each event to the activity it affected and to who caused it. So the agent builds the chronology first and writes the narrative from it.')}
      {exhibit('B', 'The chronology, with its gaps',
               '<p class="lede2">Each event is dated, linked to schedule activities, and backed by its sources. Missing evidence is shown, not hidden.</p>' + chrono,
               'The gap is the most valuable output', 'Reviewers told me the most useful thing was knowing where evidence was thin while site could still produce it. The gap finder went from an afterthought to a headline feature.')}
      {exhibit('C', 'The rule: cite it or drop it',
               '<p class="lede2">The drafter may only state what a linked record supports, and a separate check confirms each citation actually backs its sentence.</p>' + rule,
               'Precision over recall', 'In a dispute, one invented fact undermines the whole document. I made “cite or drop” a hard constraint, not a style guide. Drafts got shorter, and reviewers preferred adding to deleting.')}
      {exhibit('D', 'The workspace', '<p class="lede2">Three views at once: what happened, the argument, and how strong it is. Every citation opens its source.</p>' + f'<div class="scr">{workspace}</div>',
               'The agent never submits', 'It drafts and assembles an evidence pack. The commercial team decides entitlement, tone and submission. It’s less “magic” in a demo, and far more trust from the people who are accountable.', wide=True)}
      {exhibit('E', 'The output', '<p class="lede2">What leaves the building: a chronological evidence pack where every statement links to its source. Click through the pages.</p>' + f'<div class="scr">{screens2.evidence_pack()}</div>',
               'The pack is the product', 'Commercial teams are judged on what they submit, so I designed backwards from the evidence pack. Every page carries its sources, and a gap is shown, never quietly papered over.', wide=True)}
      {exhibit('F', 'How it works', arch,
               'Why a pipeline, not one big prompt', 'Each specialised step (extract, link, build the timeline, draft, find gaps) can be tested on its own, so a citation failure is traced to its cause rather than argued about.', wide=True)}
      {exhibit('G', 'Alternatives considered', table(['Option', 'Upside', 'Downside', 'Call'], [
                ['Chat with project records', 'Already existed; flexible', 'No timeline or causality; nothing to audit', '<span class="v v--no">Not enough</span>'],
                ['Fill in a claim template', 'Predictable', 'Can’t reason across photos, chat and schedules', '<span class="v v--no">Rejected</span>'],
                ['One long-context model pass', 'Simple to build', 'Weak citations, high cost, doesn’t scale to a full project history', '<span class="v v--no">Rejected</span>'],
                ['Specialised agents with cite-or-drop', 'Each step testable; citations enforced', 'More parts to run', '<span class="v v--go">The bet</span>']], pick=3),
               'Photos are evidence too', 'Vision captions plus photo metadata (time and location) let “the laydown area was empty on 6 March” be proven. I limited processing to the delay window to control cost.')}
      {exhibit('H', 'How we knew it was right', mtree('Evidence packs accepted by reviewers with only light edits',
                'It counts value the commercial team actually used, not drafts generated.',
                [('Time to first cited draft', 'from a blank page'), ('Citation support rate', 'sentence ↔ source'), ('Gap recall vs. experts', 'missed gaps are costly'), ('Reviewer edit distance', 'how much was rewritten')],
                [('Unsupported statements in exported packs', 'target 0'), ('Wrong event-to-activity links', 'blocks release'), ('Reviewer override rate', 'trust signal')]) +
                '<ol class="proc"><li><b>Shadow on closed claims</b><span>Compared the agent’s chronology with what experts had built.</span></li><li><b>Assist on live projects</b><span>Drafts used alongside the usual process.</span></li><li><b>Gap alerts while work is live</b><span>Weak evidence flagged during the project, not after.</span></li></ol>',
               'Golden sets from experts', 'Golden chronologies were built with commercial experts, and every reviewer edit went back in. The citation check had its own targets, because everything depends on it.', wide=True)}

      <section class="findings reveal" data-toc="Findings">
        <p class="ex__k">Findings</p>
        <h2>What changed for commercial teams</h2>
        <div class="vd">
          <div><h5>Before</h5><p>Weeks later, someone searches diaries, chat, photos and email by hand, writes from memory, and discovers gaps during the dispute.</p></div>
          <div class="after"><h5>After</h5><p>A dated, linked chronology and a cited draft arrive with the gaps already flagged. A person sets the position and exports an evidence pack.</p></div>
        </div>
        <p class="carry">The same pattern (strict citations, visible gaps, a person signing off) became the template for other high-stakes agents on the platform.</p>
        <div class="reflect" style="margin-top:22px">
          <div><i>1</i><h4>Move gap alerts earlier in the project</h4><p>The biggest value was prevention: prompting site to record things as they happened. I’d make that the first release.</p></div>
          <div><i>2</i><h4>Staff citation checking like a product</h4><p>Everything depends on it. It deserves its own owner and targets.</p></div>
          <div><i>3</i><h4>Show what was removed</h4><p>Showing removed sentences built more trust than any accuracy number.</p></div>
        </div>
      </section>
    </div>
'''

css = screens2.CSS + '''
.c-hero { padding-top: clamp(36px, 5vw, 70px); padding-bottom: 40px; }
.cover { --ink: #ecebe6; --paper: #17181c; position: relative; margin-top: 6px; padding: clamp(26px, 4vw, 48px); border-radius: 6px; background: var(--paper); color: var(--ink); box-shadow: 0 1px 0 rgba(0,0,0,.05), 0 30px 60px -30px rgba(0,0,0,.5); background-image: linear-gradient(90deg, transparent 54px, rgba(255, 120, 90, .35) 54px, rgba(255, 120, 90, .35) 55px, transparent 55px), radial-gradient(120% 90% at 100% 0%, rgba(255,158,107,.08), transparent 60%); border: 1px solid var(--line-2); }
.cover__top { display: flex; gap: 10px 24px; flex-wrap: wrap; align-items: center; font: 500 11.5px/1 var(--mono); text-transform: uppercase; letter-spacing: .08em; color: #8f8a80; padding-left: 40px; }
.stamp { margin-left: auto; padding: 6px 10px; border: 2px solid #ff7a5c; color: #ff7a5c; border-radius: 4px; transform: rotate(-4deg); font-weight: 700; }
.cover h1 { margin-top: 26px; padding-left: 40px; font-family: var(--serif); font-weight: 400; font-size: clamp(36px, 5.4vw, 72px); line-height: 1; letter-spacing: -0.03em; max-width: 16ch; }
.cover h1 em { font-style: italic; color: #ff9e6b; }
.cover > p { margin-top: 20px; padding-left: 40px; max-width: 62ch; font-size: 17px; line-height: 1.6; color: #a9a59c; }
.cover__foot { margin-top: 30px; padding: 16px 0 0 40px; border-top: 1px dashed rgba(255,255,255,.14); display: flex; gap: 14px 40px; flex-wrap: wrap; font-size: 14px; }
.cover__foot small { display: block; font: 500 10px/1 var(--mono); text-transform: uppercase; letter-spacing: .08em; color: #7d786e; margin-bottom: 6px; }

.brief { padding-bottom: 40px; }
.ex { display: grid; grid-template-columns: minmax(0, 1fr) 260px; gap: clamp(24px, 4vw, 56px); padding: clamp(48px, 7vw, 88px) 0; border-top: 1px solid var(--line); }
.ex__main { min-width: 0; }
.ex__k { font: 600 12px/1 var(--mono); text-transform: uppercase; letter-spacing: .1em; color: var(--hue); display: inline-flex; align-items: center; gap: 10px; }
.ex__k::before { content: ""; width: 22px; height: 2px; background: var(--hue); }
.ex h2, .findings h2 { margin: 12px 0 0; font-family: var(--serif); font-weight: 400; font-size: clamp(30px, 3.8vw, 46px); line-height: 1.05; letter-spacing: -0.03em; }
.lede2 { margin: 14px 0 26px; font-size: 17px; line-height: 1.6; color: var(--muted); max-width: 62ch; }
.ex__note { align-self: start; position: sticky; top: 100px; padding: 18px 18px 20px; border-left: 2px solid var(--hue); background: color-mix(in srgb, var(--hue) 6%, transparent); border-radius: 0 14px 14px 0; }
.ex__note span { font: 600 10.5px/1 var(--mono); text-transform: uppercase; letter-spacing: .1em; color: var(--hue); }
.ex__note h4 { margin: 10px 0 6px; font: 400 20px/1.2 var(--serif); }
.ex__note p { font-size: 14px; line-height: 1.6; color: var(--muted); }

.collage { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 18px; padding: 10px 4px; }
.cl { --paper: #1b1c21; padding: 14px 15px; border-radius: 8px; background: var(--paper); color: #e6e4de; border: 1px solid rgba(255,255,255,.08); transform: rotate(var(--r)); box-shadow: 0 14px 26px -16px rgba(0,0,0,.55); font-size: 13.5px; line-height: 1.45; transition: transform .3s; }
.cl:hover { transform: rotate(0) scale(1.03); z-index: 2; }
.cl small { display: block; font: 500 10px/1.3 var(--mono); text-transform: uppercase; letter-spacing: .06em; color: #8a8579; margin-bottom: 8px; }
.cl--diary { background-image: repeating-linear-gradient(transparent 0 21px, rgba(255,255,255,.06) 21px 22px); font-family: "Bradley Hand", "Segoe Print", cursive; font-size: 15px; }
.cl--chat { background: #13201a; }
.bub { display: inline-block; padding: 6px 10px; border-radius: 12px; background: #23302a; margin-bottom: 6px; }
.bub.me { background: #1f5a34; margin-left: 30px; }
.cl--photo .ph { height: 92px; border-radius: 3px; background: linear-gradient(160deg, #9aa3a8, #6b7378 60%, #b5a78c); display: flex; align-items: flex-end; padding: 6px; margin-bottom: 8px; }
.cl--photo .ph span { font: 500 10px/1 var(--mono); color: #fff; background: rgba(0,0,0,.35); padding: 3px 5px; border-radius: 3px; }
.cl--issue b { display: block; font-size: 15px; }
.cl--issue .st { display: inline-block; margin-top: 8px; font: 600 10.5px/1 var(--mono); padding: 4px 7px; border-radius: 4px; background: rgba(255,69,58,.16); color: #ff6b63; }
.gantt { position: relative; height: 34px; margin: 4px 0 8px; background: repeating-linear-gradient(90deg, rgba(255,255,255,.08) 0 1px, transparent 1px 12.5%); }
.gantt i { position: absolute; height: 10px; border-radius: 3px; }
.gantt .pl { top: 4px; background: #5c636b; }
.gantt .ac { top: 19px; background: #d9612b; }
.cl--sched span { font-size: 12px; color: #8f8a80; }
.cl--mail { background: #1b1a26; }

.tl { list-style: none; position: relative; padding-left: 0; }
.tl::before { content: ""; position: absolute; left: 92px; top: 8px; bottom: 8px; width: 2px; background: var(--line-2); }
.tl li { display: grid; grid-template-columns: 80px minmax(0, 1fr); column-gap: 32px; padding: 12px 0; position: relative; }
.tl li::before { content: ""; position: absolute; left: 87px; top: 18px; width: 12px; height: 12px; border-radius: 50%; background: var(--bg); border: 2px solid var(--hue); }
.tl time { font: 600 13px/1.6 var(--mono); color: var(--muted); text-align: right; }
.tl p { font-size: 16px; line-height: 1.55; }
.tl .srcs { grid-column: 2; display: flex; gap: 6px; flex-wrap: wrap; margin-top: 6px; }
.tl .src { display: inline-block; font: 600 11px/1 var(--mono); padding: 5px 8px; border-radius: 6px; background: color-mix(in srgb, var(--hue) 14%, transparent); color: var(--hue); }
.tl .gap { background: repeating-linear-gradient(135deg, transparent 0 10px, color-mix(in srgb, #ff6b63 7%, transparent) 10px 20px); border-radius: 12px; }
.tl .gap::before { border-color: #ff6b63; border-style: dashed; }
.tl .gap time { color: #ff6b63; }
.tl .src.miss { background: color-mix(in srgb, #ff6b63 16%, transparent); color: #ff6b63; }

.draft { padding: 28px clamp(20px, 3vw, 36px); border-radius: 10px; background: #17181c; color: #ecebe6; border: 1px solid var(--line-2); box-shadow: 0 24px 50px -30px rgba(0,0,0,.5); font: 400 clamp(17px, 1.7vw, 20px)/1.6 var(--serif); }
.draft p + p { margin-top: 14px; }
.draft sup { font: 600 10px/1 var(--mono); padding: 2px 5px; border-radius: 4px; background: rgba(10,132,255,.2); color: #6cb6ff; vertical-align: 3px; }
.draft .cut s { color: #7d786e; text-decoration-color: #ff453a; text-decoration-thickness: 2px; }
.draft .cut span { display: block; margin-top: 4px; font: 500 12px/1.4 var(--mono); color: #ff6b63; }

.scr { overflow-x: auto; padding-bottom: 8px; }
.scr .screen { min-width: 740px; }
.ex--wide .ex__main { min-width: 0; }

.proc { list-style: none; counter-reset: p; margin-top: 18px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; }
.proc li { counter-increment: p; padding: 16px; border-radius: 14px; border: 1px solid var(--line); }
.proc li::before { content: "Step " counter(p); font: 600 10.5px/1 var(--mono); text-transform: uppercase; letter-spacing: .08em; color: var(--hue); }
.proc b { display: block; margin: 8px 0 4px; font-size: 15px; }
.proc span { font-size: 13.5px; color: var(--muted); line-height: 1.5; }

.findings { padding: clamp(48px, 7vw, 88px) 0 20px; border-top: 1px solid var(--line); }
.vd { margin-top: 24px; display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
.vd > div { padding: 22px; border-radius: 16px; border: 1px solid var(--line); }
.vd h5 { margin: 0 0 10px; font: 600 11px/1 var(--mono); text-transform: uppercase; letter-spacing: .08em; color: var(--faint); }
.vd .after { border-color: color-mix(in srgb, var(--hue) 50%, var(--line)); background: color-mix(in srgb, var(--hue) 6%, transparent); }
.vd .after h5 { color: var(--hue); }
.vd p { font-size: 16px; line-height: 1.6; }
.carry { margin-top: 16px; font: italic 400 20px/1.4 var(--serif); max-width: 60ch; }

@media (max-width: 1000px) {
  .ex { grid-template-columns: minmax(0, 1fr); }
  .ex__note { position: static; }
  .collage { grid-template-columns: 1fr 1fr; }
  .proc { grid-template-columns: 1fr; }
}
@media (max-width: 640px) {
  .cover { background-image: none; }
  .cover__top, .cover h1, .cover > p, .cover__foot { padding-left: 0; }
  .stamp { margin-left: 0; }
  .collage { grid-template-columns: 1fr; }
  .tl::before { left: 66px; }
  .tl li { grid-template-columns: 56px minmax(0, 1fr); column-gap: 26px; }
  .tl li::before { left: 61px; }
  .tl time { font-size: 11.5px; }
  .vd { grid-template-columns: minmax(0, 1fr); }
}
'''

shell('claims-agent', 'Claims Agent',
      'How I led an AI agent that turns a construction project’s daily records into a cited claim chronology, and shows reviewers where the evidence is thin.',
      '#ff9e6b', 'Laminar', '', body, css, screens2.JS, hero=(workspace, 'linear-gradient(135deg,#5a1606 0%,#ea580c 55%,#fdba74 100%)'))
