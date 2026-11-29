from lib import *

wave = ''.join(f'<i style="animation-delay:{(i * 83) % 900}ms"></i>' for i in range(26))
status = '<div class="p-status"><span>9:41</span><span class="isl"></span><span>●●●</span></div>'
phone1 = f'''<div class="phone"><div class="screen">{status}
  <div class="p-body">
    <div class="s-row"><span class="p-title">New issue</span><span class="s-pill ok sdot">On-prem</span></div>
    <div class="p-tabs"><span class="on">Voice</span><span>Form</span><span>Photos</span></div>
    <div class="s-card" style="font-size:12.5px;line-height:1.55">
      <span class="s-lbl">Live transcript</span>
      “Fire stopping missing around the cable tray penetration, <b>level three, gridline C4</b>, riser two side. Looks like the drylining crew skipped it. Needs fixing before the inspection Friday<span class="s-faint">…</span>”
    </div>
    <div class="s-card" style="font-size:11px"><span class="s-lbl">Site vocabulary matched</span>
      <div style="display:flex;gap:5px;flex-wrap:wrap"><span class="s-pill brand">gridline C4</span><span class="s-pill brand">riser 2</span><span class="s-pill brand">fire stopping</span><span class="s-pill brand">drylining</span></div></div>
    <div class="p-mic"><div class="p-wave">{wave}</div><button aria-hidden="true"></button><span class="s-faint" style="font-size:10.5px">Release to finish · audio stays on site</span></div>
  </div></div></div>'''

phone2 = f'''<div class="phone"><div class="screen">{status}
  <div class="p-body">
    <div class="s-row"><span class="p-title">Check &amp; submit</span><span class="s-faint" style="font-size:11px">Issue form</span></div>
    <div class="p-field"><small>Title</small><div>Missing fire stopping at cable tray penetration</div></div>
    <div class="s-grid2"><div class="p-field"><small>Location</small><div>L3 · C4 · Riser 2</div></div><div class="p-field"><small>Category</small><div>Fire stopping</div></div></div>
    <div class="p-field low"><small>Responsible <span>check</span></small><div>Northside Drylining Ltd</div></div>
    <div class="s-grid2"><div class="p-field"><small>Priority</small><div>High</div></div><div class="p-field"><small>Due</small><div>Thu, before inspection</div></div></div>
    <div class="p-field miss"><small>Photo <span>required</span></small><div>+ Add a photo</div></div>
    <div class="s-card" style="font-size:10.5px;background:var(--a-bg2)"><b>Why “check”?</b> Two drylining firms are on this project. Confidence 0.62.</div>
    <div class="p-cta"><span>Edit</span><span class="pri">Submit issue</span></div>
  </div></div></div>'''

phones = f'<div class="phone-pair">{phone1}{phone2}</div>'

arch = '<div class="flow">' + row([
    node('Phone app', 'hold to talk; works offline and queues', small='On site'),
    node('Site network', 'Wi-Fi or private LTE'),
    node('On-prem inference node', 'one GPU server or VM in the customer’s data centre', 'hot')], chain=True) + row([
    node('Voice detection + denoise', 'trims silence, handles plant noise', small='Inside the node'),
    node('Speech recognition', 'open-weight model + site vocabulary', 'hot'),
    node('Field extractor', 'small LLM; output must match the form schema', 'hot'),
    node('Validator', 'required fields, project lists, confidence')], chain=True) + row([
    node('Confirm screen', 'a person checks and submits; never auto-filed', 'human', small='Output'),
    node('Issue Tracker / daily report / any form', 'the form definition is the schema'),
    node('Telemetry, on-prem', 'error rates and edits, no audio')]) + \
    '<div class="flow__band"><b>Data boundary</b><span>Audio, transcripts and models stay inside the customer network. Nothing goes to a third-party API.</span></div></div>'

C = dict(
    slug='voice-to-forms', company='Laminar', crumb='Laminar · Shape', hue='#6cb6ff',
    title='On-prem Voice to Forms',
    desc='How I led an on-premise voice AI pipeline that turns a spoken note on a construction site into a structured issue, report or form, with nothing leaving the customer’s network.',
    h1='Say it on site. <em>File it</em> without typing, or the cloud.',
    dek='Site teams log issues wearing gloves, in noise, often with no signal. Some of our customers’ sites, such as nuclear and data-centre programmes, can’t send audio to any cloud. I led an on-premise voice pipeline that turns a spoken note into a structured issue, daily report or form, with the speech and language models running inside the customer’s own network.',
    meta=[('Role', 'Senior AI PM · 0→1 owner'), ('Users', 'Site engineers, supervisors, safety and quality inspectors'),
          ('Constraint', 'No audio or text may leave the customer network'), ('Approach', 'On-prem speech recognition + small LLM · schema-constrained extraction')],
    outcomes=[('0 bytes', 'of audio or transcripts leave the customer network', False), ('Any form', 'the form definition is the extraction schema', True),
              ('Field-level trust', 'Low-confidence fields are flagged; missing ones are requested', True), ('Offline first', 'Capture without signal; sync when back on the network', True)],
    chapters=[
        ('tldr', 'In short', 'The short version', tldr(
            'Typing a full issue on site is slow, so reports were short, late or skipped. For regulated customers, cloud speech APIs were ruled out completely.',
            'One voice pipeline that runs inside the customer’s network. Speech recognition tuned to site language, and a small LLM that fills any form’s schema, with a person confirming before anything is filed.',
            'Site teams speak an issue and check a pre-filled form in seconds, including on sites where cloud AI isn’t allowed.')),

        ('context', 'Context', 'Two problems in one', prose(
            '<p class="lead">There were two blockers. Forms were too slow to fill on site, and the customers who most needed better records couldn’t use cloud AI at all.</p>',
            '<p>Shape already used AI to turn rough site notes and photos into structured issues. But nuclear and data-centre programmes have strict data-residency and security rules, and audio of their sites can’t go to a third-party API. Those same programmes have the strictest record-keeping requirements. They had the most to gain and couldn’t use the feature.</p>') +
            reframe('“Add voice input to the app.”', 'Let anyone on any site turn speech into a correct, structured record, without the data ever leaving the customer’s network.')),

        ('discovery', 'Discovery', 'What we heard on site', insights([
            ('The form is the friction', 'People happily describe a problem out loud, but typed reports were short and filed at the end of the shift.', 'Capture at the moment, by voice. Structure it afterwards.'),
            ('Regulated sites can’t send audio out', 'Security teams required everything, including model inference, to run inside their network.', 'On-prem is a requirement, so one deployable package has to fit on a single server.'),
            ('Generic speech recognition fails on site language', 'Gridlines (“C4”), equipment tags, trade names, accents and plant noise all broke off-the-shelf models.', 'Add site vocabulary and tune on real site audio, not benchmarks.'),
            ('A wrong field is worse than an empty one', 'A wrongly assigned issue goes to the wrong firm, and work stalls quietly.', 'Show confidence per field, ask for missing required fields, and never submit automatically.'),
        ])),

        ('bet', 'Options &amp; the bet', 'Where should the model run?', table(
            ['Option', 'Upside', 'Downside', 'Call'], [
                ['Cloud speech API', 'Best out-of-the-box accuracy', 'Banned for regulated customers; sends audio to a third party', '<span class="v v--no">Rejected</span>'],
                ['Fully on the phone', 'Most private; works offline', 'Older phones can’t run a model good enough for site jargon', '<span class="v v--later">Capture only</span>'],
                ['On-prem server in the customer’s network', 'Private, fast and accurate enough; one package for every regulated customer', 'We operate hardware we don’t own', '<span class="v v--go">The bet</span>'],
                ['Better typed forms, no AI', 'No model risk', 'Doesn’t fix the core friction', '<span class="v v--no">Baseline only</span>'],
            ], pick=2) +
            decisions([
                ('Model size', 'Small models, chosen to fit one server', 'An open-weight speech model plus a small LLM, sized to run on one GPU server with predictable latency. I set latency and accuracy bars on the customer’s target hardware, not on our dev machines.', 'Less raw quality than the largest models, made up for with site vocabulary and schema constraints.'),
                ('Generality', 'The form definition is the schema', 'Extraction is constrained to each form’s field schema and its lists of allowed values, so issues, daily reports and inspections all work without a custom model.', 'Free-form nuance gets lost. The original transcript is attached to every record.'),
                ('Trust', 'A person always confirms', 'A confirm screen with field-level confidence. Low-confidence fields are highlighted and missing required fields are requested.', 'One extra tap, in exchange for no wrong records filed automatically.'),
            ])),

        ('system', 'The system', 'How it works', fig(arch, 1, 'The full pipeline runs inside the customer’s data boundary. The highlighted parts carry the product risk: where it runs, how it handles site language, and keeping output inside the schema.')),

        ('design', 'Design', 'Speak, then check', prose(
            '<p>Two screens, two jobs. <strong>Capture</strong> needs to work one-handed, in noise and offline. <strong>Confirm</strong> shows the person what to check, not what to read: confident fields look settled, uncertain ones stand out, and missing ones ask for input.</p>') +
            fig(phones, 2, 'Capture and confirm (recreated, fictional data). “Responsible” is flagged because two drylining firms are on the project. The required photo is requested before submitting.')),

        ('quality', 'Quality', 'Evaluated on site audio, not benchmarks', evalstack([
            ('Site audio golden set', 'Real recordings grouped by noise level, accent and trade, with expert transcripts and expected form fields.', 'before release'),
            ('Word error rate on site terms', 'Measured separately for gridlines, equipment tags and trade names, where generic models fail.', 'every model change'),
            ('Field-level accuracy', 'Exact match for each field, plus whether the model correctly flagged low confidence.', 'every model change'),
            ('Hardware performance', 'p95 latency and throughput on the customer’s reference server.', 'per release'),
            ('Edits on confirm', 'Which fields people correct, recorded on-prem without audio.', 'production'),
        ]) + mtree('Voice-captured records submitted without re-typing',
                   'It measures captures that turned into a correct record, not microphone taps.',
                   [('Field accuracy', 'per field, per form'), ('Word error rate on site terms', 'by noise level'), ('Time from speaking to submitting', 'seconds, not minutes'), ('Share of issues captured by voice', 'per site')],
                   [('Wrong fields after confirm', 'should trend to 0'), ('p95 latency on target hardware', 'per release'), ('Data leaving the network', 'must be 0, and audited')])),

        ('launch', 'Rollout', 'From lab audio to a regulated site', phases([
            ('Step 1', 'Lab audio', 'Scripted site phrases recorded with plant noise added.', 'field accuracy at the agreed bar'),
            ('Step 2', 'Recorded site audio', 'Pilot crews recorded real notes, with consent.', 'site-term error rate within budget'),
            ('Step 3', 'One regulated site', 'Deployed on the customer’s server and signed off by their security team.', 'security sign-off, latency target met'),
            ('Step 4', 'Repeatable package', 'Turned into a standard deployment for other on-prem customers.', 'install runbook, monitoring included'),
        ])),

        ('impact', 'Impact', 'What changed on site', ba(
            ['Notes scribbled on paper or WhatsApp', 'Typed into a form at the end of the shift, or never', 'Regulated sites excluded from AI features', 'Issues vague or assigned to the wrong firm'],
            ['Spoken at the moment, even offline', 'A structured form arrives pre-filled for a quick check', 'The same AI runs inside regulated customers’ networks', 'Confidence flags catch the wrong firm before submission']) +
            prose('<p>This work is also why I later built <a href="https://chndr-prksh.github.io/evoo/" style="border-bottom:1px solid var(--line-2)">EVOO</a> in public: on-device voice dictation for Mac running my own fine-tuned model, using the same idea that private voice AI shouldn’t need the cloud.</p>')),

        ('reflect', 'Reflections', 'What I’d do differently', learn([
            ('Collect site audio before choosing a model', 'Benchmarks misled us early on. A small set of real site recordings told us more than any leaderboard.'),
            ('Treat the hardware as part of the product', 'Install time, monitoring and updates on customer servers were as much a part of adoption as accuracy. I’d plan for them from the first spec.'),
        ])),
    ])

if __name__ == "__main__":
    page(C)
