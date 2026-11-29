"""On-prem voice to forms — told by following one spoken sentence through the pipeline."""
from lib import mtree, evalstack
from shell import shell, crumbs, sec_head, meta_line
from c4_voice import phone2
import screens2

import random
random.seed(7)
bars = ''.join(f'<i style="--h:{h}"></i>' for h in [round(0.15 + random.random() * 0.85 * (0.35 if 18 < i < 26 or i > 92 else 1), 2) for i in range(110)])

conditions = [
    ('85 dB', 'Plant noise', 'Generators, breakers and wind.', 'Voice detection and denoising on the server; evaluated on noisy site audio, not studio speech.'),
    ('🧤', 'Gloves and ladders', 'One hand, no typing, no fine taps.', 'Hold-to-talk with a thumb-sized target; one screen to confirm.'),
    ('0 bars', 'No signal', 'Basements, risers, steel frames.', 'Capture offline and queue; process when the phone reaches the site network.'),
    ('C4', 'Site language', 'Gridlines, tags, trade names, accents.', 'Site vocabulary loaded from each project’s own data.'),
    ('↯', 'Out-of-order speech', 'The location comes last, the deadline in the middle.', 'Extraction against the form’s schema, not line by line.'),
    ('🔒', 'Regulated networks', 'Nuclear and data centres: no audio leaves the site.', 'Everything runs on one on-prem server inside the customer network.'),
]
cond = ''.join(f'<div class="cond reveal"><b>{a}</b><h4>{h}</h4><p>{p}</p><p class="resp">{r}</p></div>' for a, h, p, r in conditions)

said = 'Fire stopping missing around the cable tray penetration, level three, gridline C4, riser two side. Looks like the drylining crew skipped it. Needs fixing before the inspection Friday.'

stages = [
    ('Capture', 'Hold, speak, release',
     f'<div class="wav big">{bars}</div><div class="wav-legend"><span><i class="sp"></i>speech kept</span><span><i class="sil"></i>silence and noise trimmed by voice detection</span><span class="s-faint">11.8 s · captured offline · queued</span></div>',
     'Capture never waits on the network. Audio is queued on the phone and processed when it reaches the site network, so a basement or riser never loses a report.'),
    ('Transcribe', 'Speech recognition that knows the site',
     '<div class="asr"><div><span class="lbl2">Generic model</span><p>Fire <s>stop in</s> missing around the cable tray penetration, level three, <s>grid line see for</s>, <s>riser to</s> side. Looks like the <s>dry lining</s> crew skipped it…</p></div>'
     '<div><span class="lbl2 ok">With site vocabulary</span><p>Fire <u>stopping</u> missing around the cable tray penetration, level three, <u>gridline C4</u>, <u>riser 2</u> side. Looks like the <u>drylining</u> crew skipped it…</p></div></div>',
     'I chose an open-weight model small enough for one server, then closed the gap with each project’s own vocabulary: gridlines, rooms, firms and equipment tags taken from its data. I measured it on site audio, never benchmarks.'),
    ('Understand', 'Pull out what the form needs',
     '<p class="ents">'
     '<mark class="e-iss">Fire stopping missing<small>issue</small></mark> around the <mark class="e-iss">cable tray penetration<small>element</small></mark>, '
     '<mark class="e-loc">level three, gridline C4, riser two<small>location</small></mark> side. Looks like the '
     '<mark class="e-who">drylining crew<small>responsible?</small></mark> skipped it. Needs fixing <mark class="e-due">before the inspection Friday<small>due</small></mark>.</p>',
     'People don’t speak in form order. A small LLM extracts against the form’s fields and allowed values, and resolves “level three, gridline C4, riser two” into one location from the project’s list.'),
    ('Fill', 'The form definition is the schema',
     '<div class="fill"><pre class="schema">{\n  "form": "Issue",\n  "fields": {\n    "title":       "text",\n    "location":    "enum: project.locations",\n    "category":    "enum: issue.categories",\n    "responsible": "enum: project.firms",\n    "due":         "date",\n    "photo":       "required"\n  }\n}</pre>'
     '<div class="filled">'
     '<div class="f"><span>Title</span><b>Missing fire stopping at cable tray penetration</b><i style="--c:.94"></i></div>'
     '<div class="f"><span>Location</span><b>L3 · C4 · Riser 2</b><i style="--c:.91"></i></div>'
     '<div class="f"><span>Category</span><b>Fire stopping</b><i style="--c:.96"></i></div>'
     '<div class="f low"><span>Responsible</span><b>Northside Drylining Ltd?</b><i style="--c:.62"></i></div>'
     '<div class="f"><span>Due</span><b>Thu, before Friday’s inspection</b><i style="--c:.83"></i></div>'
     '<div class="f miss"><span>Photo</span><b>Required: ask the user</b><i style="--c:0"></i></div></div></div>',
     'Because any form’s definition can act as the schema, the same pipeline fills issues, daily reports and inspections with no custom model per form. Output can only use values the project allows.'),
    ('Confirm', 'A person always submits',
     f'<div class="confirm">{phone2}<div class="confirm__notes"><p><b>Confident fields look settled.</b> Nothing to re-read.</p><p><b>Uncertain fields stand out.</b> “Responsible” is flagged because two drylining firms are on this project.</p><p><b>Missing fields ask.</b> The required photo is requested before submit.</p><p class="s-faint">Never auto-filed. A wrong firm on an issue quietly stalls the work.</p></div></div>',
     'One extra tap to confirm, in exchange for no wrong record ever filed automatically. What people correct here, recorded without audio, became our main quality signal.'),
]
stage_list = ''.join(f'<button class="st{" on" if i == 0 else ""}" data-i="{i}"><span>{i + 1}</span><b>{k}</b><small>{h}</small></button>' for i, (k, h, *_) in enumerate(stages))
stage_views = ''.join(f'<div class="sv{" on" if i == 0 else ""}" data-i="{i}"><div class="sv__vis">{vis}</div><div class="why"><b>Product decision</b>{d}</div></div>' for i, (k, h, vis, d) in enumerate(stages))

boundary = '''<div class="bmap">
  <div class="bmap__net">
    <span class="bmap__tag">Customer network · nothing crosses this line</span>
    <div class="bm-row">
      <div class="bm"><small>Site</small><b>Phone app</b><span>hold to talk · offline queue</span></div>
      <div class="bm-arr">→</div>
      <div class="bm"><small>Site network</small><b>Wi-Fi / private LTE</b><span>encrypted in transit</span></div>
      <div class="bm-arr">→</div>
      <div class="bm bm--node"><small>On-prem inference node · 1 GPU server</small>
        <div class="bm-inner"><span>Voice detection</span><span>Speech recognition + site vocabulary</span><span>Extractor LLM (schema)</span><span>Validator</span></div></div>
      <div class="bm-arr">→</div>
      <div class="bm"><small>Laminar platform</small><b>Issue Tracker · reports · forms</b><span>transcript attached to record</span></div>
    </div>
  </div>
  <div class="bmap__out"><b>Cloud speech APIs</b><span>Best accuracy out of the box, but blocked for regulated customers.</span></div>
</div>'''

body = f'''
    <header class="sec v-hero">
      <div class="wrap">
        {crumbs('Laminar', 'Laminar')}
        <h1 class="h1">Say it on site. <em>File it</em> without typing, or the cloud.</h1>
        <p class="sec-lede">Site teams record issues wearing gloves, in noise, often with no signal. Some of our customers’ sites can’t send audio to any cloud. I led an on-prem voice pipeline that turns one spoken sentence into a correct, structured record.</p>
        {meta_line([('Role', 'Senior AI PM · 0→1 owner'), ('Users', 'Site engineers, supervisors, safety and quality inspectors'), ('Constraint', 'No audio or text leaves the customer network')])}
        <div class="said reveal"><div class="wav">{bars}</div><p>“{said}”</p></div>
      </div>
    </header>

    <section class="sec sec--tint">
      <div class="wrap">
        {sec_head('01 — Design constraints', 'Built for the <em>worst ten seconds</em> of a site worker’s day',
                  'I didn’t design for the demo room. I designed for the moment someone spots a problem on a ladder, in a riser, with gloves on. Each constraint became a requirement.')}
        <div class="conds">{cond}</div>
      </div>
    </section>

    <section class="sec" id="follow">
      <div class="wrap">
        {sec_head('02 — Follow one sentence', 'From 11 seconds of speech to <em>a filed issue</em>',
                  'Step through what happens to the sentence above. Each stage carries one product decision.')}
        <div class="stepper">
          <div class="st-list" role="tablist">{stage_list}</div>
          <div class="st-views">{stage_views}</div>
        </div>
      </div>
    </section>

    <section class="sec sec--tint">
      <div class="wrap">
        {sec_head('03 — Where it lands', 'In the office, it’s <em>just a better issue</em>',
                  'Voice-captured issues arrive in the same tracker as everything else, structured, assigned and with the recording and transcript attached. Click an issue, then press play.')}
        <div class="scroll-x reveal">{screens2.issue_inbox()}</div>
      </div>
    </section>

    <section class="sec">
      <div class="wrap">
        {sec_head('04 — Where it runs', 'The data boundary <em>is the product</em>',
                  'For nuclear and data-centre programmes, the question wasn’t “how accurate is it?” but “where does the audio go?”. So I specified the whole pipeline to fit on one server inside their network, and made that the standard package.')}
        {boundary}
        <div class="cols-3" style="margin-top:16px">
          <div class="why"><b>Rejected</b>Cloud speech API: best accuracy out of the box, but banned for regulated customers.</div>
          <div class="why"><b>Capture only</b>Fully on the phone: the most private option, but older phones can’t run a model good enough for site jargon.</div>
          <div class="why"><b>The bet</b>One on-prem server: private and accurate enough, with one package for every regulated customer.</div>
        </div>
      </div>
    </section>

    <section class="sec sec--tint">
      <div class="wrap">
        {sec_head('05 — Quality', 'Measured on <em>site audio</em>, not benchmarks')}
        {evalstack([
            ('Site audio golden set', 'Real recordings grouped by noise level, accent and trade, with expert transcripts and expected fields.', 'before release'),
            ('Error rate on site terms', 'Gridlines, tags and trade names scored separately, because that’s where generic models fail.', 'every model change'),
            ('Field-level accuracy', 'Exact match per field, plus whether low confidence was correctly flagged.', 'every model change'),
            ('Target-hardware performance', 'p95 latency and throughput on the customer’s reference server.', 'per release'),
            ('Edits on confirm', 'Which fields people correct, recorded on-prem without audio.', 'production')])}
        {mtree('Voice captures submitted without re-typing',
               'It measures captures that became a correct record, not microphone taps.',
               [('Field accuracy', 'per field, per form'), ('Site-term error rate', 'by noise level'), ('Time from speaking to submitting', 'seconds, not minutes'), ('Share of issues by voice', 'per site')],
               [('Wrong fields after confirm', 'trend to 0'), ('p95 latency on target box', 'per release'), ('Data leaving the network', 'must be 0, and audited')])}
      </div>
    </section>

    <section class="sec">
      <div class="wrap">
        {sec_head('06 — Looking back', 'What I’d do <em>differently</em>')}
        <div class="reflect">
          <div><i>1</i><h4>Record site audio before picking a model</h4><p>Benchmarks misled us early. A small set of real site recordings told us more than any leaderboard.</p></div>
          <div><i>2</i><h4>The server is part of the product</h4><p>Install time, monitoring and updates on customer hardware mattered as much as accuracy. I’d spec them from day one.</p></div>
          <div><i>3</i><h4>Then I built it again, in public</h4><p>The same idea, that private voice AI shouldn’t need the cloud, became <a href="https://chndr-prksh.github.io/evoo/" style="color:var(--hue)">EVOO</a>: on-device dictation for Mac with my own fine-tuned model.</p></div>
        </div>
      </div>
    </section>
'''

css = screens2.CSS + '''
.v-hero { padding-top: clamp(40px, 6vw, 80px); }
.h1 { font-family: var(--serif); font-weight: 400; font-size: clamp(40px, 6vw, 80px); line-height: 1; letter-spacing: -0.035em; max-width: 16ch; }
.h1 em { font-style: italic; color: var(--hue); }
.wav { display: flex; align-items: center; gap: 3px; height: 70px; }
.wav i { flex: 1; height: calc(var(--h) * 100%); border-radius: 3px; background: var(--hue); opacity: .85; transform-origin: center; animation: wv 2.4s ease-in-out infinite; animation-delay: calc(var(--h) * -3s); }
@keyframes wv { 50% { transform: scaleY(.55); } }
.said { margin-top: 40px; padding: 24px 26px; border-radius: 20px; border: 1px solid var(--line); background: var(--surface); }
.said p { margin-top: 18px; font: italic 400 clamp(19px, 2.1vw, 26px)/1.4 var(--serif); max-width: 60ch; }

.conds { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px; }
.cond { padding: 22px; border-radius: 18px; border: 1px solid var(--line); background: var(--bg); }
.cond b { display: block; font: 400 34px/1 var(--serif); color: var(--hue); margin-bottom: 14px; }
.cond h4 { margin: 0 0 4px; font-size: 16.5px; font-weight: 600; }
.cond p { font-size: 14px; color: var(--muted); line-height: 1.55; }
.cond .resp { margin-top: 12px; padding-top: 12px; border-top: 1px dashed var(--line-2); color: var(--text); }
.cond .resp::before { content: "→ "; color: var(--hue); }

.stepper { display: grid; grid-template-columns: 250px minmax(0, 1fr); gap: 26px; align-items: start; }
.stepper > *, .st { min-width: 0; }
.st-list { display: grid; gap: 6px; position: sticky; top: 96px; }
.st { all: unset; cursor: pointer; display: grid; grid-template-columns: 30px 1fr; column-gap: 12px; padding: 12px 14px; border-radius: 14px; border: 1px solid var(--line); transition: background .2s, border-color .2s; }
.st span { grid-row: span 2; width: 30px; height: 30px; border-radius: 50%; display: grid; place-items: center; font: 600 12px/1 var(--mono); border: 1px solid var(--line-2); color: var(--muted); }
.st b { font-size: 15px; }
.st small { font-size: 12.5px; color: var(--faint); }
.st:hover { border-color: var(--line-2); }
.st.on { background: color-mix(in srgb, var(--hue) 10%, transparent); border-color: color-mix(in srgb, var(--hue) 50%, var(--line)); }
.st.on span { background: var(--hue); color: #0b0c10; border-color: transparent; }
.st:focus-visible { outline: 2px solid var(--hue); }
.sv { display: none; animation: fadeup .45s cubic-bezier(.2,.7,.2,1); }
.sv.on { display: block; }
@keyframes fadeup { from { opacity: 0; transform: translateY(10px); } }
.sv__vis { padding: 26px; border-radius: 20px; border: 1px solid var(--line); background: var(--bg-2); min-height: 300px; display: flex; flex-direction: column; justify-content: center; }
.wav.big { height: 150px; }
.wav.big i:nth-child(n+19):nth-child(-n+26), .wav.big i:nth-child(n+93) { background: var(--faint); opacity: .35; animation: none; }
.wav-legend { display: flex; flex-wrap: wrap; gap: 8px 22px; margin-top: 18px; font-size: 13px; color: var(--muted); }
.wav-legend i { display: inline-block; width: 14px; height: 8px; border-radius: 3px; margin-right: 6px; vertical-align: 1px; }
.wav-legend .sp { background: var(--hue); } .wav-legend .sil { background: var(--faint); opacity: .5; }
.asr { display: grid; gap: 14px; }
.asr > div { padding: 18px; border-radius: 14px; background: var(--bg); border: 1px solid var(--line); }
.lbl2 { display: block; font: 500 10.5px/1 var(--mono); text-transform: uppercase; letter-spacing: .08em; color: var(--faint); margin-bottom: 10px; }
.lbl2.ok { color: var(--hue); }
.asr p { font-size: 17px; line-height: 1.6; }
.asr s { text-decoration: none; background: color-mix(in srgb, #ff6b63 22%, transparent); color: #ff8a83; border-radius: 4px; padding: 0 3px; }
.asr u { text-decoration: none; background: color-mix(in srgb, var(--hue) 22%, transparent); border-radius: 4px; padding: 0 3px; }
.ents { font: 400 clamp(20px, 2vw, 25px)/2.3 var(--serif); }
.ents mark { position: relative; background: color-mix(in srgb, var(--c) 20%, transparent); color: inherit; border-bottom: 2px solid var(--c); padding: 0 3px; border-radius: 4px; }
.ents mark small { position: absolute; left: 0; top: -1.5em; font: 600 10px/1 var(--mono); text-transform: uppercase; letter-spacing: .06em; color: var(--c); white-space: nowrap; }
.e-iss { --c: #ff9e6b; } .e-loc { --c: #6cb6ff; } .e-who { --c: #f0c75a; } .e-due { --c: #4fd1a1; }
.fill { display: grid; grid-template-columns: minmax(0, .9fr) minmax(0, 1.1fr); gap: 18px; align-items: start; }
.schema { margin: 0; padding: 16px; border-radius: 14px; background: #0e1013; color: #c9ccd3; font: 500 12px/1.6 var(--mono); overflow-x: auto; border: 1px solid var(--line); }
.filled { display: grid; gap: 8px; }
.f { display: grid; grid-template-columns: 96px 1fr 60px; gap: 10px; align-items: center; padding: 10px 12px; border-radius: 12px; border: 1px solid var(--line); background: var(--bg); font-size: 14px; }
.f span { font: 500 10.5px/1 var(--mono); text-transform: uppercase; letter-spacing: .06em; color: var(--faint); }
.f i { height: 6px; border-radius: 6px; background: linear-gradient(90deg, var(--hue) calc(var(--c) * 100%), var(--line) 0); }
.f.low { border-color: color-mix(in srgb, #f0a85a 60%, var(--line)); background: color-mix(in srgb, #f0a85a 8%, var(--bg)); }
.f.low i { background: linear-gradient(90deg, #f0a85a calc(var(--c) * 100%), var(--line) 0); }
.f.miss { border-style: dashed; border-color: #ff6b63; }
.f.miss b { color: #ff8a83; font-weight: 500; }
.confirm { display: grid; grid-template-columns: auto 1fr; gap: 30px; align-items: center; }
.confirm__notes p { font-size: 15px; line-height: 1.55; color: var(--muted); }
.confirm__notes p + p { margin-top: 12px; }
.confirm__notes b { color: var(--text); }

.bmap { display: grid; grid-template-columns: minmax(0, 1fr) 220px; gap: 18px; align-items: stretch; }
.bmap__net { position: relative; padding: 38px 20px 22px; border-radius: 22px; border: 2px solid var(--hue); background: color-mix(in srgb, var(--hue) 5%, transparent); }
.bmap__tag { position: absolute; top: -12px; left: 20px; padding: 3px 10px; border-radius: 999px; background: var(--hue); color: #0b0c10; font: 600 11px/1.4 var(--mono); text-transform: uppercase; letter-spacing: .05em; }
.bm-row { display: grid; grid-template-columns: 1fr auto 1fr auto 1.7fr auto 1fr; gap: 8px; align-items: center; }
.bm { padding: 14px; border-radius: 14px; border: 1px solid var(--line-2); background: var(--bg); }
.bm small { display: block; font: 500 10px/1.3 var(--mono); text-transform: uppercase; letter-spacing: .07em; color: var(--faint); margin-bottom: 6px; }
.bm b { display: block; font-size: 14px; }
.bm span { font-size: 12.5px; color: var(--muted); }
.bm--node { border-color: var(--hue); }
.bm-inner { display: grid; gap: 5px; }
.bm-inner span { padding: 5px 8px; border-radius: 7px; background: var(--surface-2); font-size: 12px; color: var(--text); }
.bm-arr { color: var(--faint); }
.bmap__out { padding: 20px; border-radius: 22px; border: 2px dashed var(--line-2); display: flex; flex-direction: column; justify-content: center; gap: 8px; position: relative; }
.bmap__out b { font-size: 15px; text-decoration: line-through; text-decoration-color: #ff6b63; text-decoration-thickness: 2px; }
.bmap__out span { font-size: 13.5px; color: var(--muted); }

@media (max-width: 1000px) {
  .conds { grid-template-columns: 1fr 1fr; }
  .stepper { grid-template-columns: 1fr; }
  .st-list { position: static; grid-template-columns: repeat(5, minmax(0, 1fr)); }
  .st { grid-template-columns: 1fr; text-align: center; justify-items: center; padding: 10px 2px; }
  .st-list { gap: 4px; }
  .st span { grid-row: auto; margin-bottom: 6px; }
  .st small { display: none; }
  .fill, .confirm { grid-template-columns: 1fr; }
  .confirm .phone { justify-self: center; }
  .bmap { grid-template-columns: 1fr; }
  .bm-row { grid-template-columns: 1fr; }
  .bm-arr { transform: rotate(90deg); justify-self: center; }
}
@media (max-width: 640px) {
  .conds { grid-template-columns: 1fr; }
  .st b { font-size: 12px; }
  .sv__vis { padding: 16px; }
  .f { grid-template-columns: 80px 1fr; }
  .f i { grid-column: 1 / -1; }
}
@media (prefers-reduced-motion: reduce) { .wav i { animation: none; } }
'''

js = screens2.JS + '''
(function () {
  var btns = document.querySelectorAll('.st'), views = document.querySelectorAll('.sv');
  function show(i) {
    btns.forEach(function (b, j) { b.classList.toggle('on', i === j); b.setAttribute('aria-selected', String(i === j)); });
    views.forEach(function (v, j) { v.classList.toggle('on', i === j); });
  }
  btns.forEach(function (b) { b.setAttribute('role', 'tab'); b.addEventListener('click', function () { show(+b.dataset.i); }); });
  document.addEventListener('keydown', function (e) {
    var cur = Array.prototype.findIndex.call(btns, function (b) { return b.classList.contains('on'); });
    if (document.activeElement && document.activeElement.classList.contains('st')) {
      if (e.key === 'ArrowDown' || e.key === 'ArrowRight') { show(Math.min(cur + 1, btns.length - 1)); btns[Math.min(cur + 1, btns.length - 1)].focus(); e.preventDefault(); }
      if (e.key === 'ArrowUp' || e.key === 'ArrowLeft') { show(Math.max(cur - 1, 0)); btns[Math.max(cur - 1, 0)].focus(); e.preventDefault(); }
    }
  });
})();
'''

shell('voice-to-forms', 'On-prem Voice to Forms',
      'How I led an on-premise voice AI pipeline that turns a spoken note on a construction site into a structured issue, report or form, with nothing leaving the customer’s network.',
      '#6cb6ff', 'Laminar', '', body, css, js, hero=(screens2.issue_inbox(), 'linear-gradient(135deg,#071f52 0%,#1d4ed8 52%,#7cb7ff 100%)'))
