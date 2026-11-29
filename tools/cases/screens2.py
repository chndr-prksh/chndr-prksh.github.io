"""Additional interactive product screens (Apple-style), shared by the v2 case studies."""
import json
from lib import bar


def dv(d):
    return "data-vals='" + json.dumps(d, ensure_ascii=False).replace("'", "&#39;") + "'"


# ---------------------------------------------------------------- Predictive maintenance: asset board
ASSETS = [
    ('TC-02', 'Tower crane', .72, 'bad', 'High', '3 hydraulic stoppages in 9 days', 'L6 slab pour · Thu',
     [('Hydraulic slowness or leaks on 4 of the last 7 days', 'D-1102 D-1106 D-1109'), ('Hours 18% over plan', 'SM-hrs'), ('Service overdue: 61 days, interval 45', 'MNT-88')],
     'L6 slab pour, Thu · critical path, 0 days of float', 'Inspect slew-ring hydraulics during Wed 13:00–15:00 planned downtime'),
    ('GEN-04', 'Generator 500 kVA', .58, 'warn', 'Watch', 'Hours 22% over plan; service overdue', 'Commissioning · Mon',
     [('Run hours 22% above plan for 2 weeks', 'SM-hrs'), ('Oil change overdue by 9 days', 'MNT-88')],
     'Commissioning, Mon · 2 days of float', 'Book an oil change during Saturday’s low-load window'),
    ('HP-11', 'Concrete pump', .41, 'warn', 'Watch', 'Line blockage noted twice', 'L6 slab pour · Thu',
     [('Line blockage noted on Day 4 and Day 8', 'D-1106')],
     'L6 slab pour, Thu · critical path', 'Flush and inspect the delivery line on Wednesday'),
    ('MEWP-07', 'Scissor lift', .12, 'ok', 'Low', 'No signals', 'Fit-out · daily', [], 'Fit-out · not critical', 'No action needed'),
]


def _asset_panel(a):
    code, kind, r, lvl, lab, drv, nxt, why, impact, rec = a
    whys = ''.join(f'<div>{t} ' + ''.join(f'<span class="s-cite">{c}</span>' for c in cs.split()) + '</div>' for t, cs in why) or '<div class="s-faint">No signals in the last 14 days.</div>'
    return f'''<div class="s-row"><b style="font-size:14px">{code} · {kind}</b><span class="s-pill {lvl} sdot">{r:.2f}</span></div>
      <div><span class="s-lbl">Why it’s flagged</span><div style="display:grid;gap:7px;font-size:12px">{whys}</div></div>
      <div class="s-card" style="background:var(--a-{'warn' if lvl != 'ok' else 'ok'}-soft);box-shadow:none"><span class="s-lbl">Impact if it fails</span><b style="font-size:12.5px">{impact}</b></div>
      <div><span class="s-lbl">Recommended</span><div class="s-card">{rec}</div></div>
      <div style="display:flex;gap:6px;margin-top:auto"><span class="s-btn pri">Draft work order</span><span class="s-btn">Snooze…</span></div>'''


def asset_board():
    rows, tpls = '', ''
    for i, a in enumerate(ASSETS):
        code, kind, r, lvl, lab, drv, nxt = a[:7]
        rows += f'''<tr data-swap="{i}"{' class="sel"' if i == 0 else ''}><td><b>{code}</b><br><span class="s-faint">{kind}</span></td>
          <td style="min-width:110px"><div class="s-row"><span class="s-pill {lvl}">{lab}</span><b>{r:.2f}</b></div><div class="s-bar-h" style="margin-top:5px"><i class="{lvl}" style="width:{int(r * 100)}%"></i></div></td>
          <td class="s-muted">{drv}</td><td>{nxt}</td></tr>'''
        tpls += f'<template data-for="{i}">{_asset_panel(a)}</template>'
    return f'''<div class="screen">{bar('Plant Health — Riverside Data Hall')}
  <div class="s-app wide-side">
    <div class="s-side"><div class="org"><i></i>Riverside Data Hall</div><a>Today</a><a class="on">Plant health</a><a>Work orders</a><a>Schedule</a><span class="grp">Sites</span><a>Data Hall · Ph 2</a><a>Riverside Logistics</a></div>
    <div class="s-main">
      <div class="s-head"><div><h6>Plant health</h6><p>46 assets · scored from today’s diaries at 07:40</p></div>
        <div class="s-seg"><span class="on" {dv({'cnt': '3', 'cap': 'on the critical path'})}>Critical path</span><span {dv({'cnt': '7', 'cap': 'across all assets'})}>All assets</span></div></div>
      <div class="s-grid4">
        <div class="s-card s-kpi"><span class="s-lbl">At risk</span><b data-k="cnt">3</b><span class="s-faint" data-k="cap">on the critical path</span></div>
        <div class="s-card s-kpi"><span class="s-lbl">Alert budget</span><b>4 of 6</b><span class="s-faint">this week</span></div>
        <div class="s-card s-kpi"><span class="s-lbl">Diary notes read</span><b>212</b><span class="s-faint">last 7 days</span></div>
        <div class="s-card s-kpi"><span class="s-lbl">Warning time</span><b>5.1 d</b><span class="s-faint">avg before a stoppage</span></div>
      </div>
      <table class="s-tbl" style="margin-top:12px"><thead><tr><th>Asset</th><th>Risk</th><th>Why</th><th>Next critical use</th></tr></thead><tbody>{rows}</tbody></table>
    </div>
    <div class="s-panel" data-swap-target>{_asset_panel(ASSETS[0])}</div>
  </div>{tpls}</div>'''


# ---------------------------------------------------------------- Voice: issue inbox (desktop)
ISSUES = [
    ('ISS-231', 'Missing fire stopping at cable tray penetration', 'L3 · C4 · Riser 2', 'Fire stopping', 'Northside Drylining Ltd', 'High', 'Thu', 'J. Okafor', '0:11',
     'Fire stopping missing around the cable tray penetration, level three, gridline C4, riser two side. Looks like the drylining crew skipped it. Needs fixing before the inspection Friday.'),
    ('ISS-229', 'Damaged insulation on chilled-water pipe', 'L2 · Plant room', 'Mechanical', 'Coolair Services', 'Medium', 'Mon', 'S. Patel', '0:08',
     'Chilled water pipe in the level two plant room, insulation’s torn about a metre, near the second valve. Coolair to sort it before handover.'),
    ('ISS-226', 'Unsecured cable drums at loading bay', 'Ground · Loading bay', 'Safety', 'Brightline Electrical', 'High', 'Today', 'M. Lewis', '0:06',
     'Three cable drums at the loading bay not chocked, on the slope. Brightline need to secure them today.'),
]


def _issue_panel(x):
    code, title, loc, cat, firm, pri, due, who, dur, said = x
    return f'''<div class="s-row"><span class="s-pill brand sdot">Filed by voice · on-prem</span><span class="s-faint">{code}</span></div>
      <h6 style="margin:2px 0 0;font-size:15px;font-weight:700;letter-spacing:-.01em">{title}</h6>
      <div class="audio"><span class="play" role="button" aria-label="Play recording"></span><div class="aw">{''.join(f'<i style="height:{h}%"></i>' for h in [30,60,45,80,55,90,40,70,35,65,50,85,45,60,30,75,55,40,65,35,50,70,45,30])}</div><span class="s-faint">{dur}</span></div>
      <div class="s-card" style="font-size:12px;line-height:1.55"><span class="s-lbl">Transcript</span>“{said}”</div>
      <div class="s-grid2">
        <div class="s-card"><span class="s-lbl">Location</span>{loc}</div><div class="s-card"><span class="s-lbl">Category</span>{cat}</div>
        <div class="s-card"><span class="s-lbl">Responsible</span>{firm}</div><div class="s-card"><span class="s-lbl">Priority · due</span>{pri} · {due}</div>
      </div>
      <div class="s-row s-faint" style="font-size:11px"><span>Captured by {who} · confirmed on phone</span><span>Audio stayed on site ✓</span></div>'''


def issue_inbox():
    rows, tpls = '', ''
    for i, x in enumerate(ISSUES):
        code, title, loc, cat, firm, pri = x[:6]
        rows += f'''<tr data-swap="{i}"{' class="sel"' if i == 0 else ''}><td><span class="mic">🎙</span></td><td><b>{title}</b><br><span class="s-faint">{code} · {loc}</span></td><td><span class="s-pill {'bad' if pri == 'High' else 'warn'}">{pri}</span></td></tr>'''
        tpls += f'<template data-for="{i}">{_issue_panel(x)}</template>'
    return f'''<div class="screen">{bar('Issue Tracker — Riverside Data Hall')}
  <div class="s-app wide-side vi">
    <div class="s-side"><div class="org"><i></i>Issue Tracker</div><a class="on">Inbox</a><a>Assigned to me</a><a>Overdue</a><span class="grp">Filters</span><a>Captured by voice</a><a>Fire stopping</a><a>Safety</a></div>
    <div class="s-main" style="padding:12px 0 0">
      <div class="s-head" style="padding:0 14px"><div><h6>Inbox</h6><p>Today · 9 new · 6 captured by voice</p></div><div class="s-seg"><span class="on">All</span><span>Voice</span></div></div>
      <table class="s-tbl"><tbody>{rows}</tbody></table>
    </div>
    <div class="s-panel" data-swap-target>{_issue_panel(ISSUES[0])}</div>
  </div>{tpls}</div>'''


# ---------------------------------------------------------------- Claims: evidence pack in a Preview-style window
PAGES = [
    ('Cover', '''<div class="pg"><p class="pg-k">Evidence pack · EOT-07</p><h3>Late structural steel delivery, Level 3</h3><p class="pg-s">Riverside Data Hall, Phase 2 · delay window 03–21 Mar</p>
      <div class="pg-meta"><div><small>Events</small>14</div><div><small>Sources</small>14</div><div><small>Unsupported statements</small>0</div><div><small>Open gaps</small>1</div></div>
      <p class="pg-f">Prepared by Claims Agent · reviewed and signed by the Commercial team</p></div>'''),
    ('Chronology', '''<div class="pg"><p class="pg-k">Section 2 · Chronology</p><table class="pg-t"><tr><th>Date</th><th>Event</th><th>Source</th></tr>
      <tr><td>03 Mar</td><td>Delivery missed; crane stood down 6 h</td><td><span class="s-cite">D-0303</span></td></tr>
      <tr><td>04 Mar</td><td>Supplier confirms 11 Mar</td><td><span class="s-cite">CH-118</span></td></tr>
      <tr><td>05 Mar</td><td>L3 erection blocked (critical path)</td><td><span class="s-cite">ISS-214</span> <span class="s-cite">P6-L3-140</span></td></tr>
      <tr><td>06 Mar</td><td>Laydown area empty</td><td><span class="s-cite">PH-0306</span></td></tr>
      <tr><td>11 Mar</td><td>Partial delivery, ~40%</td><td><span class="s-cite">D-0311</span></td></tr>
      <tr class="gap"><td>14–16 Mar</td><td>No record: requested from site</td><td>—</td></tr>
      <tr><td>21 Mar</td><td>Erection complete</td><td><span class="s-cite">D-0321</span></td></tr></table></div>'''),
    ('Photos', '''<div class="pg"><p class="pg-k">Appendix A · Photographs</p><div class="pg-ph"><div><i></i><small>PH-0306 · 06 Mar 07:58 · gridline C laydown</small></div><div><i class="b"></i><small>PH-0311 · 11 Mar 10:12 · partial delivery</small></div><div><i class="c"></i><small>PH-0321 · 21 Mar 16:40 · erection complete</small></div></div></div>'''),
    ('Sources', '''<div class="pg"><p class="pg-k">Appendix B · Source index</p><ol class="pg-src"><li><b>D-0303</b> Site diary, 03 Mar, Shift Manager</li><li><b>CH-118</b> Site chat, 04 Mar 08:12</li><li><b>ISS-214</b> Issue, opened 05 Mar</li><li><b>P6-L3-140</b> Programme activity, rev. 14</li><li><b>PH-0306</b> Photo, 06 Mar 07:58</li><li><b>D-0311</b> Site diary, 11 Mar</li><li><b>E-0312</b> Email, 12 Mar</li><li><b>D-0321</b> Site diary, 21 Mar</li></ol></div>'''),
]


def evidence_pack():
    side = ''.join(f'<a data-swap="{i}"{" class=on" if i == 0 else ""}><span class="thumb"><i></i><i></i><i></i></span>{n}</a>' for i, (n, _) in enumerate(PAGES))
    tpls = ''.join(f'<template data-for="{i}">{h}</template>' for i, (_, h) in enumerate(PAGES))
    return f'''<div class="screen preview">{bar('EOT-07 Evidence Pack.pdf — 4 pages')}
  <div class="s-app">
    <div class="s-side pv-side">{side}</div>
    <div class="s-main pv-main"><div data-swap-target>{PAGES[0][1]}</div>
      <div class="pv-bar"><span class="s-btn">Export evidence pack</span><span class="s-faint">Every statement links to its source record</span></div></div>
  </div>{tpls}</div>'''


# ---------------------------------------------------------------- Trinkerr: creator insights (iPhone)
def creator_phone():
    st = '<div class="p-status"><span>9:41</span><span class="isl"></span><span>●●●</span></div>'
    wk = {'rep': '4.6', 'sv': '312', 'rp': '48', 'fl': '+126', 'rch': '18.4k', 'bars': ''.join(f'<i style="height:{h}%"></i>' for h in [30, 45, 38, 60, 72, 55, 88])}
    mo = {'rep': '4.5', 'sv': '1,204', 'rp': '211', 'fl': '+540', 'rch': '71k', 'bars': ''.join(f'<i style="height:{h}%"></i>' for h in [40, 52, 48, 66, 58, 74, 80])}
    return f'''<div class="phone"><div class="screen">{st}
  <div class="p-body">
    <div class="s-row"><span class="p-title">Insights</span><span class="s-avatar" style="background:#2f5bea;width:28px;height:28px">AK</span></div>
    <div class="p-tabs"><span class="on" {dv(wk)}>Week</span><span {dv(mo)}>Month</span></div>
    <div class="rep"><div class="ring"><b data-k="rep">4.6</b><small>reputation</small></div><div class="rep-t"><b>Top analyst</b><span>Earned from saves and discussion, not likes</span></div></div>
    <div class="s-grid2"><div class="s-card s-kpi"><span class="s-lbl">Saves</span><b data-k="sv">312</b></div><div class="s-card s-kpi"><span class="s-lbl">Replies</span><b data-k="rp">48</b></div></div>
    <div class="s-card"><div class="s-row"><span class="s-lbl" style="margin:0">Reach from the ranked feed</span><b data-k="rch" style="font-size:13px">18.4k</b></div><div class="cbars" data-k="bars">{wk['bars']}</div></div>
    <div class="s-card" style="font-size:11.5px"><b>Followers</b> <span data-k="fl">+126</span> · <span class="s-faint">analysis threads drive 71%</span></div>
  </div></div></div>'''


# ---------------------------------------------------------------- Platform: approval queue
QUEUE = [
    ('Early-warning notice', 'Delay early-warning', '0.68', 'Riverside Data Hall', 'Create notice: L3 steel delay is likely to affect the L3 deck pour (critical path).', ['D-0303', 'ISS-214', 'P6-L3-140']),
    ('Client weekly summary', 'Weekly roll-up', '0.71', 'Harbour Campus', 'Send summary to client: 3 activities slipped, 2 recovered; RFI-88 still blocking façade.', ['D-0311']),
    ('Close safety observation', 'Safety follow-up', '0.62', 'North Data Centre', 'Mark OBS-41 as closed: photo shows guard rail reinstated.', ['PH-0306']),
]


def _q_panel(q):
    t, agent, conf, proj, prop, cites = q
    return f'''<div class="s-row"><span class="s-pill warn sdot">Needs approval</span><span class="s-faint">confidence {conf} &lt; 0.75</span></div>
      <h6 style="margin:2px 0 0;font-size:15px;font-weight:700">{t}</h6><p class="s-faint" style="margin-top:-6px">{agent} · {proj}</p>
      <div class="s-card"><span class="s-lbl">Proposed action</span>{prop}</div>
      <div><span class="s-lbl">Evidence</span>{''.join(f'<span class="s-cite">{c}</span> ' for c in cites)}</div>
      <div class="s-card" style="font-size:11.5px"><span class="s-lbl">Policy checks</span>✓ No commercial values for subcontractors &nbsp; ✓ Every fact cited</div>
      <div style="display:flex;gap:6px;margin-top:auto"><span class="s-btn pri">Approve</span><span class="s-btn">Reject</span></div>'''


def approval_queue():
    rows, tpls = '', ''
    for i, q in enumerate(QUEUE):
        rows += f'<tr data-swap="{i}"{" class=sel" if i == 0 else ""}><td><b>{q[0]}</b><br><span class="s-faint">{q[1]} · {q[3]}</span></td><td><span class="s-pill warn">{q[2]}</span></td></tr>'
        tpls += f'<template data-for="{i}">{_q_panel(q)}</template>'
    return f'''<div class="screen">{bar('Agent Studio — Approvals')}
  <div class="s-app wide-side">
    <div class="s-side"><div class="org"><i></i>Agent Studio</div><a>Agents</a><a class="on">Approvals</a><a>Audit log</a><span class="grp">Quality</span><a>Evals</a><a>Monitoring</a></div>
    <div class="s-main"><div class="s-head"><div><h6>Approvals</h6><p>14 waiting · oldest 5 h</p></div><div class="s-seg"><span class="on">Mine</span><span>Team</span></div></div>
      <table class="s-tbl"><tbody>{rows}</tbody></table></div>
    <div class="s-panel" data-swap-target>{_q_panel(QUEUE[0])}</div>
  </div>{tpls}</div>'''


CSS = '''
.vi .s-tbl td { padding: 11px 14px; }
.vi .mic { display: inline-grid; place-items: center; width: 26px; height: 26px; border-radius: 50%; background: var(--a-brand-soft); font-size: 13px; }
.audio { display: grid; grid-template-columns: 30px 1fr auto; gap: 10px; align-items: center; padding: 8px 10px; border-radius: 10px; background: var(--a-bg); box-shadow: 0 0 0 .5px var(--a-line); }
.audio .play { width: 28px; height: 28px; border-radius: 50%; background: var(--a-brand); position: relative; cursor: pointer; }
.audio .play::after { content: ""; position: absolute; left: 11px; top: 8px; border-left: 9px solid #fff; border-top: 6px solid transparent; border-bottom: 6px solid transparent; }
.audio.on .play::after { left: 9px; top: 9px; width: 3px; height: 10px; border: 0; background: #fff; box-shadow: 6px 0 0 #fff; }
.audio .aw { display: flex; align-items: center; gap: 2px; height: 26px; }
.audio .aw i { flex: 1; border-radius: 2px; background: var(--a-faint); opacity: .55; }
.audio.on .aw i { background: var(--a-brand); opacity: 1; animation: pw 1s ease-in-out infinite; }
.preview .s-app { grid-template-columns: 130px minmax(0, 1fr); min-height: 460px; }
.pv-side { align-items: center; gap: 10px; padding-top: 16px; }
.pv-side a { flex-direction: column; gap: 6px; font-size: 11px; color: var(--a-muted); padding: 6px; width: 100%; }
.pv-side a::before { display: none; }
.pv-side .thumb { width: 62px; height: 80px; background: #2c2c2e; border-radius: 3px; box-shadow: 0 1px 3px rgba(0,0,0,.25); display: grid; gap: 4px; padding: 10px 8px; align-content: start; }
.pv-side .thumb i { height: 3px; border-radius: 2px; background: #48484a; }
.pv-side .thumb i:first-child { width: 70%; background: #ff9e6b; opacity: .7; }
.pv-side a.on { background: transparent; color: var(--a-text); }
.pv-side a.on .thumb { box-shadow: 0 0 0 3px var(--a-brand); }
.pv-main { background: var(--a-bg3); padding: 22px; display: flex; flex-direction: column; gap: 14px; }
.pg { background: #232326; color: #e5e5ea; border-radius: 4px; box-shadow: 0 0 0 .5px rgba(255,255,255,.08), 0 8px 24px rgba(0,0,0,.45); padding: 28px 30px; min-height: 340px; font-family: "Iowan Old Style", "Fraunces", Georgia, serif; }
.pg-k { font: 600 10.5px/1 -apple-system, sans-serif; text-transform: uppercase; letter-spacing: .08em; color: #ff9e6b; }
.pg h3 { margin: 12px 0 6px; font-size: 24px; font-weight: 500; line-height: 1.15; }
.pg-s { color: #98989d; font-size: 14px; }
.pg-meta { margin: 24px 0; display: grid; grid-template-columns: repeat(4, 1fr); border-top: 1px solid #3a3a3c; border-bottom: 1px solid #3a3a3c; }
.pg-meta div { padding: 12px 8px; font-size: 22px; }
.pg-meta small { display: block; font: 500 10px/1.2 -apple-system, sans-serif; color: #98989d; margin-bottom: 4px; }
.pg-f { font: 400 11.5px/1.4 -apple-system, sans-serif; color: #98989d; }
.pg-t { width: 100%; border-collapse: collapse; margin-top: 12px; font: 400 12.5px/1.4 -apple-system, sans-serif; }
.pg-t th { text-align: left; font-weight: 600; color: #98989d; border-bottom: 1px solid #48484a; padding: 6px 4px; font-size: 11px; }
.pg-t td { border-bottom: 1px solid #2f2f31; padding: 7px 4px; }
.pg-t tr.gap td { color: #ff6b63; background: rgba(255,69,58,.1); }
.pg-t .s-cite { background: rgba(10,132,255,.2); color: #64b5ff; }
.pg-ph { margin-top: 14px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; }
.pg-ph i { display: block; height: 110px; border-radius: 2px; background: linear-gradient(160deg, #9aa3a8, #6b7378 60%, #b5a78c); }
.pg-ph i.b { background: linear-gradient(160deg, #8a96a3, #4f5d6b 55%, #c9a26a); }
.pg-ph i.c { background: linear-gradient(160deg, #a7b0b8, #77828c 50%, #d8c3a0); }
.pg-ph small { display: block; margin-top: 6px; font: 400 10.5px/1.3 -apple-system, sans-serif; color: #98989d; }
.pg-src { margin-top: 12px; display: grid; gap: 7px; font: 400 12.5px/1.4 -apple-system, sans-serif; list-style: none; padding: 0; }
.pg-src b { display: inline-block; width: 86px; color: #64b5ff; font-weight: 600; }
.pv-bar { display: flex; align-items: center; gap: 12px; }
.rep { display: flex; align-items: center; gap: 12px; }
.ring { width: 66px; height: 66px; border-radius: 50%; display: grid; place-items: center; text-align: center; background: conic-gradient(#ff9f0a 0 92%, var(--a-fill) 0); position: relative; flex: none; }
.ring::before { content: ""; position: absolute; inset: 6px; border-radius: 50%; background: var(--a-bg); }
.ring b, .ring small { position: relative; }
.ring b { font-size: 19px; line-height: 1; display: block; }
.ring small { font-size: 8.5px; color: var(--a-muted); }
.rep-t b { display: block; font-size: 14px; }
.rep-t span { font-size: 11px; color: var(--a-muted); }
.cbars { display: flex; align-items: flex-end; gap: 5px; height: 64px; margin-top: 8px; }
.cbars i { flex: 1; border-radius: 4px 4px 2px 2px; background: linear-gradient(180deg, #ff9f0a, #ff7a00); transition: height .4s; }
.shot { margin-top: 22px; }
.shot__cap { margin-top: 12px; font-size: 13.5px; color: var(--faint); }
.shot__cap b { color: var(--muted); font-weight: 600; }
.scroll-x { overflow-x: auto; padding-bottom: 10px; }
.scroll-x > .screen { min-width: 860px; }
.side-by { display: grid; grid-template-columns: auto minmax(0, 1fr); gap: 34px; align-items: center; }
.side-by p { font-size: 16px; line-height: 1.65; color: var(--muted); }
.side-by p + p { margin-top: 12px; }
.side-by b { color: var(--text); }
@media (max-width: 900px) { .side-by { grid-template-columns: 1fr; } .side-by .phone { justify-self: center; } }
'''

JS = '''
document.addEventListener('click', function (e) {
  var p = e.target.closest('.audio .play'); if (p) { p.parentElement.classList.toggle('on'); }
});
'''
