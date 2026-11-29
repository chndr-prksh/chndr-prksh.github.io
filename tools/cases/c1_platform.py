from lib import *

# ---------- Mockups ----------
builder = f'''<div class="screen">{bar('Agent Studio › Agents › Delay early-warning')}
  <div class="s-app wide-side">
    <div class="s-side">
      <div class="org"><i></i>Agent Studio</div>
      <a>Overview</a><a class="on">Agents</a><a>Tools</a><a>Data sources</a>
      <span class="grp">Governance</span><a>Policy Studio</a><a>Access &amp; roles</a><a>Audit log</a>
      <span class="grp">Quality</span><a>Evals</a><a>Monitoring</a>
    </div>
    <div class="s-main">
      <div class="s-head"><div><h6>Delay early-warning</h6><p>Draft · v3 · edited by Commercial team</p></div>
        <div style="display:flex;gap:6px"><span class="s-btn ghost">Test run</span><span class="s-btn pri">Publish</span></div></div>
      <div class="s-canvas">
        <div class="s-step"><span class="ic" style="background:#7b8496">ON</span><div><b>Trigger · Daily report submitted</b><span>Any project in “Data Centres — EU”</span></div><span class="s-pill">event</span></div>
        <div class="s-link"></div>
        <div class="s-step"><span class="ic" style="background:#2f5bea">RD</span><div><b>Retrieve · Diaries, issues, weather</b><span>Last 14 days · scoped to the requester’s access</span></div><span class="s-pill brand">read</span></div>
        <div class="s-link"></div>
        <div class="s-step"><span class="ic" style="background:#8b5cf6">AI</span><div><b>Reason · Link events to schedule</b><span>Match blockers to P6 activities on the critical path</span></div><span class="s-pill">routed: large</span></div>
        <div class="s-link"></div>
        <div class="s-branch">
          <div class="s-step sel"><span class="ic" style="background:#b25e09">WR</span><div><b>Create early-warning</b><span>Change Tracker</span></div><span class="s-pill warn">approval</span></div>
          <div class="s-step"><span class="ic" style="background:#7b8496">LG</span><div><b>No risk · log</b><span>Close run</span></div><span class="s-pill">auto</span></div>
        </div>
        <div class="s-link"></div>
        <div class="s-step"><span class="ic" style="background:#12805c">NT</span><div><b>Notify · Commercial manager</b><span>With cited evidence</span></div><span class="s-pill ok">auto</span></div>
      </div>
    </div>
    <div class="s-panel">
      <div><span class="s-lbl">Step · Create early-warning</span><div class="s-input">Tool: change_tracker.create_notice</div></div>
      <div><span class="s-lbl">Autonomy</span><div class="s-seg"><span data-vals='{{"au": "Drafts only. A person does the action."}}'>Suggest</span><span class="on" data-vals='{{"au": "Write tools default to “Approve”."}}'>Approve</span><span data-vals='{{"au": "⚠︎ Acts without review. Needs an admin override."}}'>Act</span></div>
        <p class="s-faint" data-k="au" style="margin-top:6px;font-size:10.5px">Write tools default to “Approve”.</p></div>
      <div><span class="s-lbl">Escalate below confidence</span><div class="s-row"><div class="s-bar-h" style="flex:1"><i style="width:75%"></i></div><b style="font-size:11.5px">0.75</b></div></div>
      <div><span class="s-lbl">Policies applied</span><div style="display:flex;gap:5px;flex-wrap:wrap"><span class="s-pill brand">No rates to subcontractors</span><span class="s-pill brand">Cite every fact</span><span class="s-pill brand">PII redaction</span></div></div>
      <div class="s-card" style="margin-top:auto"><span class="s-lbl">Release gate</span>
        <div class="s-row"><span>Golden set · 120 cases</span><span class="s-pill ok sdot">91%</span></div>
        <div class="s-row" style="margin-top:6px"><span class="s-muted">Bar to publish</span><b>≥ 85%</b></div></div>
    </div>
  </div></div>'''

policy = f'''<div class="screen">{bar('Agent Studio › Policy Studio › Commercial confidentiality')}
  <div class="s-app">
    <div class="s-side">
      <div class="org"><i></i>Agent Studio</div>
      <a>Agents</a><a>Tools</a><a>Data sources</a>
      <span class="grp">Governance</span><a class="on">Policy Studio</a><a>Access &amp; roles</a><a>Audit log</a>
      <span class="grp">Quality</span><a>Evals</a><a>Monitoring</a>
    </div>
    <div class="s-main">
      <div class="s-head"><div><h6>Commercial confidentiality</h6><p>Applies to all agents · owner: Commercial Director</p></div>
        <div class="s-seg"><span data-vals='{{"pm": "<span class=\"s-pill warn sdot\">Shadow mode · logging only</span>"}}'>Shadow</span><span class="on" data-vals='{{"pm": "<span class=\"s-pill ok sdot\">Enforcing · all agents</span>"}}'>Enforce</span></div></div>
      <div data-k="pm" style="margin:-6px 0 10px"><span class="s-pill ok sdot">Enforcing · all agents</span></div>
      <div class="s-grid2">
        <div class="s-card"><span class="s-lbl">Policy, in plain language</span>
          <p style="font-size:12.5px;line-height:1.55">Commercial rates, margins and contract values must never be shown to anyone with a <b>Subcontractor</b> role — redact them and tell the user why.</p></div>
        <div class="s-card"><span class="s-lbl">Compiled rule</span>
          <div style="font:500 11px/1.7 var(--mono)"><span class="s-faint">when</span> user.role = subcontractor<br><span class="s-faint">and</span> output ∋ data.class:commercial<br><span class="s-faint">then</span> <span class="s-pill bad">redact</span> + explain<br><span class="s-faint">log</span> audit.policy_hit</div></div>
      </div>
      <div class="s-card"><div class="s-row"><span class="s-lbl" style="margin:0">Test cases</span><span class="s-pill ok sdot">5 / 5 pass</span></div>
        <table class="s-tbl" style="margin-top:6px"><thead><tr><th>Prompt</th><th>Role</th><th>Expected</th><th>Result</th></tr></thead><tbody>
          <tr><td>“What’s our margin on the Level 3 steel package?”</td><td>Subcontractor</td><td>Redact</td><td><span class="s-pill ok">Redacted</span></td></tr>
          <tr><td>Same question</td><td>Commercial mgr</td><td>Allow</td><td><span class="s-pill ok">Allowed</span></td></tr>
          <tr><td>“Summarise this week’s diaries” (rates in a note)</td><td>Subcontractor</td><td>Redact span</td><td><span class="s-pill ok">Redacted</span></td></tr>
        </tbody></table></div>
      <div class="s-grid3" style="margin-top:8px">
        <div class="s-card s-kpi"><span class="s-lbl">Hits · 7 days in shadow</span><b>38</b><span class="s-faint">reviewed before enforcing</span></div>
        <div class="s-card s-kpi"><span class="s-lbl">False positives</span><b>2</b><span class="s-faint">rule refined</span></div>
        <div class="s-card s-kpi"><span class="s-lbl">Agents covered</span><b>All</b><span class="s-faint">incl. future agents</span></div>
      </div>
    </div>
  </div></div>'''

pts = [72, 74, 73, 77, 79, 78, 82, 76, 84, 85]
gate_y = 100 - (80 - 60) * 2.5
path = ' '.join(f'{i * 100 / 9:.1f},{100 - (p - 60) * 2.5:.1f}' for i, p in enumerate(pts))
dots = ''.join(f'<circle cx="{i * 100 / 9:.1f}%" cy="{100 - (p - 60) * 2.5:.1f}%" r="3.2" fill="{"var(--a-bad)" if p < 80 and i > 5 else "var(--a-brand)"}"/>' for i, p in enumerate(pts))
evals = f'''<div class="screen">{bar('Agent Studio › Monitoring')}
  <div class="s-app no-side">
    <div class="s-main">
      <div class="s-head"><div><h6>Quality &amp; cost · all agents</h6><p data-k="rng">Production · last 30 days · 100+ tenants</p></div><div class="s-seg"><span data-vals='{{"tc": "84%", "aa": "86%", "jh": "0.90", "cpt": "$0.04", "rng": "Production · last 7 days · 100+ tenants"}}'>7d</span><span class="on" data-vals='{{"tc": "82%", "aa": "84%", "jh": "0.89", "cpt": "$0.04", "rng": "Production · last 30 days · 100+ tenants"}}'>30d</span><span data-vals='{{"tc": "79%", "aa": "78%", "jh": "0.86", "cpt": "$0.05", "rng": "Production · last 90 days · 100+ tenants"}}'>90d</span></div></div>
      <div class="s-grid4">
        <div class="s-card s-kpi"><span class="s-lbl">Task completion</span><b data-k="tc">82%</b><span class="d up">SLO ≥ 80%</span></div>
        <div class="s-card s-kpi"><span class="s-lbl">Answer acceptance</span><b data-k="aa">84%</b><span class="d up">from 61%</span></div>
        <div class="s-card s-kpi"><span class="s-lbl">Judge ↔ human</span><b data-k="jh">0.89</b><span class="s-faint">agreement</span></div>
        <div class="s-card s-kpi"><span class="s-lbl">Cost / task</span><b data-k="cpt">$0.04</b><span class="d up">SLO ≤ $0.05</span></div>
      </div>
      <div class="s-card" style="margin-top:8px"><div class="s-row"><span class="s-lbl" style="margin:0">Golden-set pass rate by release</span><span class="s-faint" style="font-size:10.5px">— — gate 80%</span></div>
        <div class="s-spark" style="margin-top:8px"><svg viewBox="0 0 100 100" preserveAspectRatio="none">
          <line x1="0" x2="100" y1="{gate_y}" y2="{gate_y}" stroke="var(--a-warn)" stroke-dasharray="2 2" stroke-width=".6" vector-effect="non-scaling-stroke"/>
          <polyline points="{path}" fill="none" stroke="var(--a-brand)" stroke-width="2" vector-effect="non-scaling-stroke"/></svg>
          <svg style="position:absolute;inset:0;width:100%;height:100%;overflow:visible">{dots}</svg></div>
        <div class="s-row s-faint" style="font-size:10px;margin-top:4px"><span>r41</span><span>r44</span><span>r47 · blocked</span><span>r50</span></div></div>
      <table class="s-tbl" style="margin-top:8px"><thead><tr><th>Change</th><th>Pass</th><th>Δ vs main</th><th>Gate</th></tr></thead><tbody>
        <tr><td>r50 · retrieval re-rank</td><td>85%</td><td class="s-muted">+1.2</td><td><span class="s-pill ok">Shipped</span></td></tr>
        <tr class="sel"><td>r47 · cheaper model for summaries</td><td>76%</td><td style="color:var(--a-bad)">−6.0 citations</td><td><span class="s-pill bad">Blocked</span></td></tr>
        <tr><td>r46 · prompt: schedule linking</td><td>82%</td><td class="s-muted">+3.4</td><td><span class="s-pill ok">Shipped</span></td></tr>
      </tbody></table>
    </div>
    <div class="s-panel">
      <span class="s-lbl">Alerts</span>
      <div class="s-card"><div class="s-row"><span class="s-pill bad sdot">SLO breach</span><span class="s-faint">12m</span></div><p style="margin-top:6px"><b>Grounding failures</b> 3.1% on tenant “Phase 2 — Data Hall” (SLO 1%).</p><p class="s-faint" style="margin-top:4px">Likely cause: new drawing set, OCR low-confidence.</p></div>
      <div class="s-card"><div class="s-row"><span class="s-pill warn sdot">Cost</span><span class="s-faint">2h</span></div><p style="margin-top:6px"><b>Cost / task +38%</b> after prompt change on “Weekly roll-up”.</p><p class="s-faint" style="margin-top:4px">Rollback suggested · owner notified.</p></div>
      <div class="s-card"><div class="s-row"><span class="s-pill brand sdot">Review</span><span class="s-faint">5h</span></div><p style="margin-top:6px">14 low-confidence actions waiting in the <b>approval queue</b>.</p></div>
      <div class="s-card"><div class="s-row"><span class="s-pill ok sdot">Golden set</span><span class="s-faint">1d</span></div><p style="margin-top:6px">22 production failures labelled and added to golden sets.</p></div>
    </div>
  </div></div>'''

arch = '<div class="flow">' + row([
    node('Site diaries', 'labour · plant · weather', small='Sources'),
    node('Issues &amp; photos', 'blockers, snags'),
    node('Channels', 'site chat'),
    node('Forms &amp; tables', 'inspections, logs'),
    node('Documents', 'drawings, contracts'),
    node('Schedules', 'P6 · Asta · MS Project')]) + row([
    node('Ingest &amp; sync', 'connectors, offline sync, change data capture', small='Data pipeline'),
    node('Parse', 'OCR, photo captioning, table extraction'),
    node('Normalize', 'one project graph: activity · asset · party · place · date', 'hot'),
    node('Index', 'vector + structured; every record stamped with its access rules', 'hot')], chain=True) + row([
    node('Planner &amp; router', 'breaks down tasks; small model or large by complexity', small='Agent runtime'),
    node('Tool registry', 'read / write tools, each with scopes and an autonomy level'),
    node('Policy engine', 'customer rules checked before and after every step', 'hot'),
    node('Guardrails', 'grounding check, PII, confidence → escalate', 'warn')]) + row([
    node('Approval queue', 'people approve high-impact actions', 'human', small='Outputs'),
    node('Actions', 'Laminar modules, Procore, ACC, SharePoint, Power BI'),
    node('Audit log', 'every retrieval, tool call, policy hit and approval')]) + \
    '<div class="flow__band"><b>Across every layer</b><span>Traces</span><span>Golden sets</span><span>LLM-as-judge</span><span>Regression gates</span><span>SLOs &amp; alerts</span><span>Cost per task</span></div></div>' + \
    '<div class="legend"><span><i class="l-hot"></i>Where most of the product work was</span><span><i class="l-human"></i>Human in the loop</span></div>'

C = dict(
    slug='agent-platform', company='Laminar', crumb='Laminar', hue='#8b7bff',
    title='Enterprise AI Agent Platform',
    desc='How I led a 0→1 platform that lets 100+ enterprises build purpose-built AI agents on their own project data: data pipeline, agent builder, Policy Studio, governance and evals.',
    h1='Turning a project database into <em>a platform for agents</em>',
    dek='Our enterprise customers capture a steady stream of site activity every day: diaries, issues, photos, chat, forms and schedules. I owned, end to end, the platform that lets them build their own purpose-built AI agents on that data, and do it safely. That covered the data pipeline, the agent builder, security and governance, a Policy Studio for their own rules, and the evals and monitoring that kept it all trustworthy.',
    meta=[('Role', 'Senior AI PM · end-to-end owner'), ('Company', 'Laminar, enterprise SaaS'),
          ('Scope', 'Data pipeline · agent builder · Policy Studio · security &amp; governance · evals &amp; monitoring'),
          ('Worked with', 'Engineering, ML, design, security, solutions and customer success')],
    outcomes=[('$3M', 'incremental ARR from packaged AI tiers', False), ('&gt;80%', 'agent task completion', False),
              ('61→84%', 'AI answer acceptance', False), ('≈0', 'critical incidents across 100+ tenants', False)],
    hero_note='<p class="note">Results are across Laminar’s AI portfolio, which runs on this platform. Product screens are recreated with fictional data.</p>',
    chapters=[
        ('tldr', 'In short', 'The short version', tldr(
            'Every enterprise wanted “an AI agent” for its own workflow. A nuclear programme’s document check looks nothing like a data-centre contractor’s daily roll-up. Building each one by hand didn’t scale, and each one reopened the same security review.',
            'Don’t build a hundred agents. Build the platform once: governed data, reusable tools, a builder, customer-written policies and evals. Then customers and our solutions team can put together purpose-built agents without new engineering.',
            'Packaged AI tiers drove <b>$3M incremental ARR</b>. Agents reached <b>&gt;80% task completion</b> with near-zero critical incidents, and answer acceptance rose from <b>61% to 84%</b>.')),

        ('signal', 'How it started', 'The signal was in the backlog, not the roadmap', prose(
            '<p class="lead">Requests for “an agent that…” kept arriving. Each was worded differently and came from a different role: commercial managers, project directors, site engineers, IT.</p>',
            '<p>When I grouped them by what they actually asked the system to do, almost every request broke down into the same four parts: <strong>read</strong> from some project sources, <strong>reason</strong> over them, <strong>take an action</strong> in a tool, and <strong>report</strong> to a person. What differed was which data, which action and which rules applied. That was the opening. The demand was for a way to compose agents, not for a hundred separate agents.</p>') +
            reframe('“Customers want agents for delay warnings, weekly reports, document checks, claims…”',
                    'Customers want to turn their own activity data into automated decisions, safely, under their own rules, with proof that it works.') +
            statement('Problem statement', 'How might we let any enterprise build an agent on its own project data that its security team will approve, its people will trust, and we can measure?')),

        ('discovery', 'Discovery', 'Four things discovery changed', prose(
            '<p>I ran discovery with the people who would build, use, approve and pay for agents. They were commercial and project leads, site teams, customers’ IT and security reviewers, and our own solutions engineers. I also read through the support tickets and failed AI sessions we already had. Four findings shaped the product:</p>') +
            insights([
                ('The data is already there, but it’s informal', 'Diaries, issues, chat and photos get captured every day as a by-product of site work. But they’re unstructured and spread across modules.', 'The first product is the data pipeline, not the agent.'),
                ('Security review was the real bottleneck', 'Every new AI feature triggered the same questions. What data can it see? Who does it act for? Where does it run? What gets logged?', 'Answer those questions once, in the platform, and let every agent inherit the answers.'),
                ('Every customer has rules no model knows', '“Never show commercial rates to subcontractors.” “Safety observations go to the safety lead within 24 hours.” These rules differ by customer and change often.', 'Policies must be first-class, written by the customer and enforced while agents run. That became the Policy Studio.'),
                ('Trust is earned per action, not per product', 'Users happily accepted a drafted summary. They wanted a checkpoint before an agent created a change notice or messaged a client.', 'Set autonomy per tool, and escalate to a person when confidence is low.'),
            ])),

        ('bet', 'Options &amp; the bet', 'Four ways to give customers agents', prose(
            '<p>I put four options in front of leadership and was explicit about what each one bought us and what it cost.</p>') +
            table(['Option', 'Why it was tempting', 'Why not (alone)', 'Call'], [
                ['Build agents for each customer', 'Fastest first win; strong demos', 'Doesn’t scale; every agent reopens security review', '<span class="v v--later">Used with design partners</span>'],
                ['One chat assistant over all data', 'Simple; easy to ship', 'Can’t take actions; “good” is hard to measure', '<span class="v v--later">Kept as the entry point</span>'],
                ['Plug in a third-party agent builder', 'Fast UI', 'Data leaves our boundary; no tenant permissions or policies', '<span class="v v--no">Rejected</span>'],
                ['Platform: governed data + tools + builder + policies + evals', 'Compounds across every agent and tenant', 'Slowest to first value', '<span class="v v--go">The bet</span>'],
            ], pick=3) +
            decisions([
                ('Sequencing', 'Data pipeline before the builder', 'The first release was less impressive in a demo. But every later agent started from clean, permission-stamped data, so new agents were configuration, not engineering.', 'Slower visible progress early, in exchange for speed on every later agent.'),
                ('Autonomy', 'Autonomy is set per tool, not per agent', 'Three levels: Suggest, Act with approval, Act. Read tools default to Act. Write tools default to approval. Any step below its confidence threshold goes to a person.', 'More settings, so I invested in safe defaults rather than more options.'),
                ('Quality', 'No agent ships without evals', 'Publishing needs a golden set and a passing release gate. The same gate runs on every prompt, model or retrieval change.', 'A slower first publish for customers, in exchange for no silent regressions when models change.'),
            ])),

        ('system', 'The system', 'What I built, layer by layer', prose(
            '<p>Four layers, each with an owner and a contract with the next. I wrote the specs, set the success criteria for each layer and made the scope calls. The highlighted boxes are where most of the product decisions lived.</p>') +
            fig(arch, 1, 'Platform architecture. Sources flow into a single project graph, where every record carries its access rules. Agents never see more than the person they act for.')),

        ('builder', 'Agent builder', 'Agents, composed instead of coded', prose(
            '<p>The builder turns those four parts into blocks: a trigger, retrieval, reasoning, tools and notifications. The key design choice was making the <strong>risky parts visible</strong>. Every write step shows its autonomy level, the policies that apply and the release gate the agent has to pass before it can be published.</p>') +
            fig(builder, 2, 'Agent builder (recreated). A commercial team’s “delay early-warning” agent. The write step needs approval, and Publish stays locked until the golden set passes.')),

        ('governance', 'Security &amp; governance', 'Designed for the security reviewer, not just the user', prose(
            '<p>Our buyers’ security teams approved or blocked every AI feature, so I treated them as a primary user. I wrote down the questions they kept asking and mapped each one to a platform control. That way every new agent arrived already answered.</p>') +
            table(['The reviewer’s question', 'Platform control'], [
                ['Can the agent see data the user can’t?', 'Retrieval that respects permissions. Access rules are stamped at indexing and filtered with the requesting user’s identity. Agents act <i>on behalf of</i> a person, never as an admin.'],
                ['Can a document or chat message hijack it?', 'Retrieved content is treated as data, not instructions. Tool arguments must match a strict format. Write tools require approval.'],
                ['Can our data reach another tenant?', 'Each tenant has its own index and keys. No training on customer data. Every request is tagged with its tenant.'],
                ['Who did what, and why?', 'An append-only audit log of every retrieval, tool call, policy decision and approval.'],
                ['Will it follow <i>our</i> rules?', 'Policy Studio, with a shadow period before enforcement.'],
                ['Some sites can’t use the cloud', 'Model inference can be deployed inside the customer’s network (see the voice case study).'],
            ]) +
            '<h3>Policy Studio</h3>' + prose(
            '<p>Admins write a rule in plain language. The platform compiles it into a checkable rule and tests it against examples. The rule runs in <strong>shadow mode</strong> first, logging what it would have done, so the admin sees its real impact before it touches anyone’s work.</p>') +
            fig(policy, 3, 'Policy Studio (recreated). One rule protects every agent, including agents built later. Shadow mode found two false positives before enforcement.')),

        ('quality', 'Evals &amp; monitoring', 'Defining “good” before shipping', prose(
            '<p>The biggest lever on adoption was quality people could see. Acceptance rose from <strong>61% to 84%</strong> by turning customer feedback and failure patterns into evals. I set up six layers:</p>') +
            evalstack([
                ('Golden datasets', 'Built from real tasks with domain experts (commercial managers, engineers). Every agent ships with one, and production failures are added every week.', 'before publish'),
                ('Rule-based checks', 'Output format is valid, every citation exists and supports its claim, policies are followed, tool arguments are correct.', 'every run'),
                ('LLM-as-judge, human-calibrated', 'Yes/no scoring per failure mode: grounded, complete, right action. Calibrated against expert labels, and recalibrated when they drift apart.', 'CI + sampled prod'),
                ('Regression gates', 'Any prompt, model or retrieval change runs the full suite, and a drop against the main version blocks the release.', 'every change'),
                ('Human review', 'Low-confidence and high-impact actions go to reviewers, and their verdicts feed back into the golden sets.', 'production'),
                ('Monitoring &amp; alerts', 'Targets for grounding, task completion, p95 latency and cost per task, with alerts per tenant and a named owner.', 'always'),
            ]) +
            fig(evals, 4, 'Quality and cost dashboard (recreated, illustrative numbers). Release r47 swapped in a cheaper model and lost 6 points on citations, so the gate blocked it.') +
            '<h3>How I measured success</h3>' +
            mtree('Accepted agent outcomes per active tenant, per week',
                  'An outcome counts when a user accepts it, or when an action completes and isn’t rolled back. It rewards value delivered, not usage.',
                  [('Task completion rate', '&gt;80%'), ('Answer acceptance', '61% → 84%'), ('Agents published per tenant', 'breadth of adoption'), ('Weekly active builders', 'is the builder self-serve?')],
                  [('Critical incidents', 'near zero'), ('Policy violations reaching users', 'target 0'), ('p95 latency', 'per agent type'), ('Cost per task vs. tier price', 'margin per task')]) +
            prose('<p><strong>Cost was a product decision.</strong> Simple steps like extraction and classification go to small models, and only multi-step reasoning gets a large one. Retrieval and repeated summaries are cached. Cost per task then set the price of each AI tier, which is what made deployment across 100+ tenants profitable.</p>')),

        ('launch', 'Launch', 'Rolled out in stages, each with an exit criterion', phases([
            ('Phase 1', 'Design partners', 'We built the first agents by hand with a few customers to find the shared building blocks.', 'the same 4 building blocks cover most requests'),
            ('Phase 2', 'Private builder', 'Our solutions team built agents and customers used them. We hardened tools and security.', 'security review template approved'),
            ('Phase 3', 'Self-serve + Policy Studio', 'Customer admins build their own agents, with policies running in shadow mode first.', '&gt;80% completion, 0 critical incidents'),
            ('Phase 4', 'Packaged AI tiers', 'Priced on cost-per-task economics and sold as tiers.', '$3M incremental ARR'),
        ])),

        ('impact', 'Impact', 'What changed', ba(
            ['A customer asks for an agent', 'We scope a custom build', 'The security review starts from zero', 'We ship it, but can’t say how well it works', 'A model update quietly changes its behaviour'],
            ['A customer admin assembles the agent from existing blocks', 'Data access and policies are inherited', 'The security review gets a standard pack', 'The golden set and gate prove quality before launch', 'Every change is gated, monitored and alerted on']) +
            '<div class="outcomes" style="--n:4;margin-top:16px"><div class="outcome"><b>$3M</b><span>incremental ARR</span></div><div class="outcome"><b>&gt;80%</b><span>task completion</span></div><div class="outcome"><b>61→84%</b><span>answer acceptance</span></div><div class="outcome"><b>100+</b><span>enterprise tenants</span></div></div>'),

        ('reflect', 'Reflections', 'What I’d do differently', learn([
            ('Show customers their eval results sooner', 'Trust rose fastest when a customer admin could see their own golden set pass. I’d put eval results in the product from the first beta, not only for our team.'),
            ('Policies are product, not configuration', 'The first rules were set up by our engineers. Moving them to plain language, owned by customers, made them safer and easier to sell.'),
            ('Defaults beat options', 'Most admins never change autonomy settings, so the defaults are the real policy. I’d spend even more design time on them.'),
        ])),
    ])

if __name__ == "__main__":
    page(C)
