from lib import *

status = '<div class="p-status"><span>9:41</span><span class="isl"></span><span>●●●</span></div>'
spark = '<div class="p-chart"><svg viewBox="0 0 100 40" preserveAspectRatio="none"><polyline points="0,30 12,28 22,31 34,22 46,24 58,15 70,17 82,9 100,6" fill="none" stroke="var(--a-ok)" stroke-width="2" vector-effect="non-scaling-stroke"/></svg></div>'

def av(c, t):
    return f'<span class="s-avatar" style="background:{c}">{t}</span>'

feed = f'''<div class="phone"><div class="screen">{status}
  <div class="p-body">
    <div class="s-row"><span class="p-title">For you</span><span class="s-pill sdot ok">Market open</span></div>
    <div class="p-tabs"><span class="on">For you</span><span>Following</span><span>Watchlist</span></div>
    <div class="p-post"><div class="who">{av('#2f5bea', 'AK')} Ankit K. <span class="s-pill brand" style="font-size:9px">Top analyst · 4.6★</span></div>
      <p>Bank Nifty holding the 20-DMA for the third session. Watching 44,200 for a breakout. Thread with levels 👇</p>{spark}
      <span class="why">Because you watch BANKNIFTY</span><div class="acts"><span>💬 48</span><span>↻ 21</span><span>♡ 312</span><span>🔖 Save</span></div></div>
    <div class="p-post"><div class="who">{av('#12805c', 'RS')} Riya S. <span>· 12m</span></div>
      <p>Q3 results recap for IT majors: margins better than expected; guidance cautious.</p>
      <span class="why">Similar traders read this</span><div class="acts"><span>💬 19</span><span>↻ 8</span><span>♡ 140</span></div></div>
  </div></div></div>'''

why = f'''<div class="phone"><div class="screen">{status}
  <div class="p-body">
    <div class="p-title">Why you’re seeing this</div>
    <div class="s-card" style="font-size:11.5px">{av('#2f5bea', 'AK')} <b>Ankit K.</b> · Bank Nifty breakout thread</div>
    <div style="display:grid;gap:8px;font-size:11.5px">
      <div class="s-row"><span>BANKNIFTY is on your watchlist</span><span class="s-pill ok">strong</span></div>
      <div class="s-row"><span>You saved 3 of Ankit’s posts</span><span class="s-pill ok">strong</span></div>
      <div class="s-row"><span>High reputation for analysis</span><span class="s-pill brand">quality</span></div>
      <div class="s-row"><span>Posted 4 min ago, market hours</span><span class="s-pill">fresh</span></div>
    </div>
    <div class="s-card" style="background:var(--a-bg2);font-size:10.5px;line-height:1.5"><b>Reputation</b> is earned through analysis that peers save and discuss, not raw likes. Unverified “tips” are never boosted.</div>
    <div style="display:grid;gap:6px;margin-top:auto">
      <span class="s-btn" style="justify-content:center">Show less from this creator</span>
      <span class="s-btn" style="justify-content:center">Not interested in BANKNIFTY</span>
    </div>
  </div></div></div>'''

phones = f'<div class="phone-pair">{feed}{why}</div>'

arch = '<div class="flow">' + row([
    node('Followed creators', '', small='Candidates'),
    node('Watchlist tickers', 'posts tagged with your stocks'),
    node('Similar traders', 'what people like you engaged with'),
    node('Trending', 'with a market-hours boost')]) + row([
    node('Filters', 'spam, blocked, unverified “tip” policy', 'warn', small='Ranking'),
    node('Scorer', 'weighted: meaningful engagement, follow, reputation, minus hide/report', 'hot'),
    node('Re-rank', 'diversity per creator and ticker; freshness decay', 'hot'),
    node('Feed + “why”', 'every item explains itself')], chain=True) + \
    '<div class="flow__band"><b>Learning loop</b><span>Impressions, dwell, saves, replies, hides</span><span>→ training data</span><span>→ offline evaluation</span><span>→ A/B test with holdout</span></div></div>'

C = dict(
    slug='trinkerr-feed', company='Trinkerr', crumb='Trinkerr · Fintech, Series A', hue='#ffb347',
    title='Personalized Feed',
    desc='How I moved Trinkerr, a social network for 1M+ traders, from a chronological to a personalized feed: +15% session duration, +12% retention, +31% creator participation.',
    h1='Ranking a trading feed for <em>value</em>, not just clicks',
    dek='Trinkerr was a social network for the trading community, Accel-backed with 1M+ users. As it grew, the chronological feed buried the best analysis under noise. I led the move to a personalized feed. That meant defining what “good” means for a trader, choosing which signals to trust, and protecting users from hype in a regulated domain.',
    meta=[('Role', 'Technical PM · feed &amp; creators'), ('Company', 'Trinkerr · Fintech, Series A'),
          ('Scope', 'Ranking objectives · signals · experiments · creator incentives'), ('Worked with', 'Data science, engineering, design, compliance')],
    outcomes=[('+15%', 'DAU session duration', False), ('+12%', 'platform retention', False), ('+31%', 'creator participation', False), ('+22%', 'engagement (likes, reposts, replies)', False)],
    chapters=[
        ('tldr', 'In short', 'The short version', tldr(
            'The chronological feed rewarded whoever posted most, not whoever posted best. Good analysis sank within minutes during market hours.',
            'A multi-objective ranker: meaningful engagement plus creator reputation, minus negative signals, with diversity and freshness rules. Hype-prone content is never boosted.',
            '<b>+15%</b> session duration, <b>+12%</b> retention, <b>+31%</b> creator participation and <b>+22%</b> engagement across the feed and UX experiments.')),

        ('context', 'Context', 'First the network, then the feed', prose(
            '<p class="lead">Before the feed, there was the network. I shaped its strategy through 100+ customer interviews, competitive analysis and regulatory research, then checked product-market fit with a beta before full rollout.</p>',
            '<p>That beta worked, and growth exposed the next problem. In a chronological feed the most active posters dominate, and in trading, activity and quality are different things. Retention depended on whether a trader found <strong>useful analysis about the stocks they care about</strong> in the first few scrolls.</p>') +
            reframe('“Make the feed more engaging.”', 'Help each trader find useful, trustworthy analysis on their stocks quickly, without rewarding hype.')),

        ('discovery', 'Discovery', 'What the data and the traders said', insights([
            ('Chronological breaks at scale', 'During market hours, posting volume spiked and good threads were pushed out of view within minutes.', 'Rank by relevance, with freshness weighted more heavily during market hours.'),
            ('In finance, engagement isn’t the same as value', 'A hot-tip post can get the most clicks and hurt the user. It also carries regulatory risk.', 'The objective includes quality and trust signals. Unverified tips are never boosted.'),
            ('Creators needed a reason to post quality', 'Thoughtful analysts posted less often than high-volume accounts and got less reach.', 'Reputation and incentive systems reward analysis that peers save and discuss.'),
            ('Traders think in tickers', 'People came in through their watchlist, not through who they followed.', 'Watchlist tickers become a primary source of candidate posts.'),
        ])),

        ('bet', 'Options &amp; the bet', 'What should the feed optimise for?', table(
            ['Option', 'Upside', 'Downside', 'Call'], [
                ['Chronological + a “Top” tab', 'Simple, transparent', 'Most users never open the second tab', '<span class="v v--no">Rejected</span>'],
                ['Optimise for clicks and likes', 'Fastest engagement lift', 'Amplifies hype and tips; risky for trust and regulation', '<span class="v v--no">Rejected</span>'],
                ['Multi-objective ranker with guardrails', 'Engagement and quality together', 'Weights need careful tuning', '<span class="v v--go">The bet</span>'],
            ], pick=2) +
            decisions([
                ('Objective', '“Meaningful” engagement over raw clicks', 'Replies, saves, long reading time and new follows count for more than likes. Hides and reports count against a post.', 'A smaller short-term lift than a click-optimised feed, in exchange for better retention.'),
                ('Sequencing', 'Readable weights first, then ML', 'Version 1 was a weighted scorer the team could reason about and tune. With data science, we moved to a learned ranker once logging and offline evaluation were ready.', 'Slower to reach the best model, but every change could be explained.'),
                ('Trust', 'Explain every recommendation', 'Each post shows why it’s there, with one-tap controls to see less. Those controls also became negative signals for the ranker.', 'More UI, but it reduced the feeling that the feed was a black box.'),
            ])),

        ('system', 'The system', 'How the feed is assembled', fig(arch, 1, 'Candidates → filters → scorer → re-rank. Most product decisions lived in the scorer and re-rank steps: what counts, how much, and what must stay diverse.')),

        ('design', 'Design', 'A feed that explains itself', prose(
            '<p>Personalisation only builds trust if people can see it. Every post carries a one-line reason, and a “why” sheet shows the signals behind it. That made ranking something users could steer, and it gave us clean negative feedback.</p>') +
            fig(phones, 2, 'Feed and “why you’re seeing this” (recreated, fictional data). Reputation reflects analysis that peers save and discuss, not raw likes.')),

        ('experiments', 'Experiments', 'What we tested, and what moved', prose(
            '<p>I ran continuous A/B tests with data science, each with a pre-registered primary metric and guardrails. A long-term holdout let us measure retention rather than novelty.</p>') +
            table(['Experiment', 'Change', 'Result'], [
                ['Ranked feed vs. chronological', 'Multi-objective scorer with diversity and freshness rules', '<span class="num-up">+15%</span> DAU session duration · <span class="num-up">+12%</span> retention'],
                ['Creator reputation &amp; incentives', 'Reputation from saves and discussion; recognition for creators', '<span class="num-up">+31%</span> creator participation'],
                ['Iterative UX', 'Media previews, nested threads', '<span class="num-up">+22%</span> engagement (likes, reposts, replies)'],
            ]) +
            mtree('Weekly retained traders who engage meaningfully',
                  'It ties the feed to whether traders come back and find value, not just whether they scroll.',
                  [('Session duration', '+15%'), ('Meaningful engagement rate', 'replies, saves, follows'), ('Active creators', '+31%'), ('Retention', '+12%')],
                  [('Hide and report rate', 'must not rise'), ('Share of feed from the top 1% of creators', 'concentration'), ('Policy-flagged posts in feed', 'target 0')])),

        ('impact', 'Impact', 'What changed', ba(
            ['Newest first, whoever posts most wins', 'Good analysis buried during market hours', 'Creators had little reason to post quality', 'Nobody knew why they saw a post'],
            ['Ranked by relevance, quality and freshness', 'Watchlist and similar-trader posts surface first', 'Reputation rewards analysis peers value', 'Each post explains itself, and users can steer it']) +
            '<div class="outcomes" style="--n:4;margin-top:16px"><div class="outcome"><b>+15%</b><span>session duration</span></div><div class="outcome"><b>+12%</b><span>retention</span></div><div class="outcome"><b>+31%</b><span>creator participation</span></div><div class="outcome"><b>+22%</b><span>engagement</span></div></div>'),

        ('reflect', 'Reflections', 'What I’d do differently', learn([
            ('Build the long-term holdout on day one', 'Early wins looked bigger than they were because of novelty. A holdout from the first test would have saved several debates.'),
            ('Bring compliance into objective design earlier', 'Their input on what must never be boosted made the ranker better, not just safer.'),
        ])),
    ])

if __name__ == "__main__":
    page(C)
