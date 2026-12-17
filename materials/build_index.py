"""Build index.html from the donor's head/style block + this course's body. Mindmap data via json.dumps."""
import json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
donor = (R.parent / "learn-yoga-with-phoebe" / "index.html").read_text()
style = donor[donor.index("<style>"):donor.index("</style>") + 8]
U = "https://phoebefu6.github.io/learn-tiktok-dance-with-phoebe/"
head = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- social:start -->
<meta name="description" content="Six illustrated theory sessions on TikTok dance for complete beginners: where short dances came from, the fifteen-second song, the body in an upright frame, ten moves and who made them, a frame lab you can play with, and credit and consent. Free, by Phoebe Fu.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Learn with Phoebe">
<meta property="og:title" content="Learn TikTok Dance with Phoebe">
<meta property="og:description" content="The story, the song, the frame, the moves and the credit. Short dances explained for people who have never made one.">
<meta property="og:url" content="{U}">
<meta property="og:image" content="{U}assets/og-cover.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Learn TikTok Dance with Phoebe">
<meta name="twitter:description" content="The story, the song, the frame, the moves and the credit.">
<meta name="twitter:image" content="{U}assets/og-cover.png">
<!-- social:end -->
<title>Learn TikTok Dance with Phoebe</title>
<link rel="stylesheet" href="assets/style.css?v=1">
{style}
</head>
'''
from pagelib import D, T, INK, SOFT, TINT, CLAY, DEEP
S = [
 ("01-where-it-came-from.html", "📱", "Session 1 · foundations", "Where it came from", "The Twist on television, the Soul Train line, Vine, Dubsmash and a fourteen-year-old in Georgia. How a dance travels, and how a name gets lost on the way.", "#34D399", '<span class="pill amber">▶ Start here</span>', ["Before the app", "Renegade", "Who got the credit"]),
 ("02-the-fifteen-second-song.html", "⏱️", "Session 2 · foundations", "The fifteen-second song", "How many eights fit in a clip, why hands act out the words, what speeding a song up does to your steps, and why a clip is a circle.", "#34D399", '<span class="pill">480 divided by the tempo</span>', ["Eights in 15 s", "The hook", "The seam"]),
 ("03-how-the-body-moves.html", "🙆", "Session 3 · foundations", "How the body moves", "Three arm sizes in metres, moves a phone cannot see, three levels in a tall picture, and what two movement studies found.", "#34D399", '<span class="pill">if you cannot go wide, go tall</span>', ["The tall frame", "Gesture size", "Flat and level"]),
 ("04-moves-and-key-poses.html", "🕺", "Session 4 · core", "Moves and key poses", "Woah, Dab, Floss, Mop, Hit the Quan, Smeeze and four more. Two drawings for each, with the people behind them and the arguments.", "#FBBF24", '<span class="pill">drawn, named, credited</span>', ["Stops and swings", "Feet that matter", "Two credits"]),
 ("05-the-frame-lab.html", "📐", "Session 5 · lab night", "The frame lab", "Move the phone, open the arms, add two friends, and see who gets cut off. Then make the end of the clip meet the beginning.", "#F87171", '<span class="pill amber">★ the lab</span>', ["Distance", "Arms cost floor", "Closing the loop"]),
 ("06-credit-and-the-feed.html", "💬", "Session 6 · deeper", "Credit and the feed", "How to write a fair caption, who must say yes before you film, what the law does and does not settle, and the choice not to post.", "#FB923C", '<span class="pill amber">🎟️ before-you-post card</span>', ["Dance credit", "Smallest yes", "Not posting"]),
]
_n = [("woah_b",0),("floss_a",1),("armroll",0),("mop_a",1),("quan_a",0),("wave_a",1),("smeeze_a",0)]
strip = '<svg viewBox="0 0 980 216" role="img" aria-label="Seven dancers in a row, each in a different key pose: Woah, Floss, arm roll, Mop, Hit the Quan, Wave and Smeeze" style="width:100%;display:block">' + "".join(f'<g fill="none" stroke="{INK}" stroke-linecap="round" stroke-linejoin="round">{D(n,14+138*i,8,1.1,alt=bool(a))}</g><text x="{80+138*i}" y="202" text-anchor="middle" font-family="Inter,Helvetica,Arial,sans-serif" font-size="13.5" font-weight="700" fill="{DEEP}">{l}</text>' for i,((n,a),l) in enumerate(zip(_n,["Woah","Floss","Arm roll","Mop","Hit the Quan","Wave","Smeeze"]))) + "</svg>"
cards = "\n".join(f'''      <a class="course-card" href="courses/{f}" style="--diff:{c}">
        <span class="cicon">{i}</span>
        <span class="cnum">{n}</span>
        <h3>{t}</h3>
        <p>{d}</p>
        <span class="meta">{m}</span>
      </a>''' for f, i, n, t, d, c, m, _ in S)
def step(k): return f'<a class="pstep" href="courses/{S[k-1][0]}">{k}</a>'
arr = '<span class="parr">→</span>'
body = f'''<body>
<header class="masthead">
  <div class="wrap">
    <div class="eyebrow">Learn with Phoebe · Dance</div>
    <h1>Learn <span class="accent">TikTok Dance</span> with Phoebe</h1>
    <p class="sub">Everyone at the party knows the same fifteen seconds of dancing, and you would like to know where it came from. Six illustrated sessions on the theory of short dances for people who have never made one: who invented them, how the song decides the steps, why the arms do the work, what the moves are called, and who deserves the credit. It is a dance made for a stage the size of a phone.</p>
    <div class="stats-row">
      <div class="stat"><b data-count="6">6</b><span>sessions</span></div>
      <div class="stat"><b data-count="10">10</b><span>moves drawn and named</span></div>
      <div class="stat"><b data-count="3">3</b><span>arm sizes, in metres</span></div>
      <div class="stat"><b data-count="15">15</b><span>seconds on the clock</span></div>
      <div class="stat"><b data-count="45">45</b><span>min per session</span></div>
    </div>
  </div>
</header>
<main class="wrap">
  <section class="section">
    <div style="margin-top:28px;border:1px solid var(--hairline);border-radius:var(--radius);background:var(--indigo-50);padding:18px 18px 10px">{strip}</div>
  </section>
  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>The six sessions 🎧 <span style="font-size:.85rem;font-weight:600;color:var(--muted)">· from the Twist to a leaving party</span></h2>
      <p class="plede">The running case is <strong>Remy, a constructed hospital porter</strong>. Dot, who has run the ward for nineteen years, is leaving in six weeks, and Remy, Bo and Ines want to make her one short dance. The people, the party and everything they write down are invented for teaching, and every page says so. The history, the dancers and the studies are real.</p>
      <p class="plede"><strong>Theory, not a dance class.</strong> You will understand short dances and be able to plan one. A web page cannot see you, so for technique find a teacher. You do not need an account on any app, and nobody here will ask you to post anything.</p>
    </div>
    <div class="course-grid">
{cards}
    </div>
    <div class="diff-legend">
      <span><i style="background:#34D399"></i>foundations</span>
      <span><i style="background:#FBBF24"></i>core</span>
      <span><i style="background:#FB923C"></i>deeper</span>
      <span><i style="background:#F87171"></i>lab night</span>
    </div>
  </section>
  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Your passport 🎫</h2>
      <p class="plede">Clear all three quiz questions in a session and it gets stamped. Six stamps means you can tell the story with names in it, cut a song into eights, choose an arm size, name a move, put a phone in the right place, and write a fair caption. Stamps live in this browser only.</p>
    </div>
    <div class="pp-strip"></div>
  </section>
  <section class="section">
    <div class="paths">
      <h2>Choose your path 🗺️</h2>
      <p class="plede">Three ways into the same fifteen seconds.</p>
      <div class="path"><b>💬 My children dance these and I want to understand</b>
        {step(1)}{arr}
        {step(4)}{arr}
        {step(6)}
        <span style="font-size:.82rem;color:var(--muted)">the story, the moves, credit and privacy</span>
      </div>
      <div class="path"><b>📐 We have a party and a phone</b>
        {step(2)}{arr}
        {step(3)}{arr}
        {step(5)}
        <span style="font-size:.82rem;color:var(--muted)">cut the song, choose the size, fit everyone in</span>
      </div>
      <div class="path"><b>🔁 The whole loop</b>
        {step(1)}{arr}{step(2)}{arr}{step(3)}{arr}{step(4)}{arr}{step(5)}{arr}{step(6)}
        <span style="font-size:.82rem;color:var(--muted)">from no idea to a finished dance with its credits</span>
      </div>
    </div>
  </section>
  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>What is certain and what is argued 🧾</h2>
      <p class="plede">Dances travel faster than their paperwork. Here is how solid each big claim is.</p>
    </div>
    <table class="clean">
      <tr><th>Claim</th><th>Status</th></tr>
      <tr><td>"TikTok invented the dance craze"</td><td><strong>Wrong.</strong> The Twist did it by television in 1960. Session 1</td></tr>
      <tr><td>"Renegade was made by a TikTok star"</td><td><strong>Wrong.</strong> Jalaiah Harmon made it, at fourteen, on other apps. Session 1</td></tr>
      <tr><td>"Songs have shorter intros because we cannot concentrate"</td><td><strong>Half.</strong> Intros did shrink. A later test did not support the reason. Session 2</td></tr>
      <tr><td>"The Woah comes from Dallas"</td><td><strong>Mostly agreed, still disputed.</strong> Houston has a claim too. Session 4</td></tr>
      <tr><td>"Russell Horning invented the Floss"</td><td><strong>Not certain.</strong> He made it famous. Similar clips are older. Session 4</td></tr>
      <tr><td>"A fifteen-second dance is too short to protect"</td><td><strong>Not settled.</strong> A US court said length is not the test. Session 6</td></tr>
      <tr><td>"Watching dance clips makes you feel bad about your body"</td><td><strong>It depends who you watch.</strong> Short tests, young women only. Session 6</td></tr>
    </table>
  </section>
  <section class="section">
    <div class="not-this">
      <h3>If you wanted something else 🧭</h3>
      <table class="clean">
        <tr><th>If your question is</th><th>Go here instead</th></tr>
        <tr><td>I want someone to teach me to dance</td><td>a local teacher or studio, or the maker's own slow version of the dance</td></tr>
        <tr><td>Where do the bounce, the rock and the groove come from?</td><td><a href="https://phoebefu6.github.io/learn-hiphop-dance-with-phoebe/">Hip-hop Dance ↗</a></td></tr>
        <tr><td>I want routines made for a whole group</td><td><a href="https://phoebefu6.github.io/learn-kpop-dance-with-phoebe/">K-pop Dance ↗</a></td></tr>
        <tr><td>I want to make something longer than fifteen seconds</td><td><a href="https://phoebefu6.github.io/learn-choreography-with-phoebe/">Choreography ↗</a></td></tr>
        <tr><td><strong>I want to understand the fifteen seconds everyone knows.</strong></td><td><strong>you are in the right place</strong></td></tr>
      </table>
    </div>
  </section>
  <section class="section mm-section">
    <h2>The knowledge map 🧠</h2>
    <p class="mm-lede">The whole path at a glance - hover a session to spotlight its concepts, click any node to jump in.</p>
    <div class="mm-wrap"><div id="mindmap"></div></div>
  </section>
  <footer class="pagefoot">
    <span>learn-tiktok-dance-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a></span>
    <span>Neighbours on the shelf: <a href="https://phoebefu6.github.io/learn-hiphop-dance-with-phoebe/">Hip-hop Dance ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-kpop-dance-with-phoebe/">K-pop Dance ↗</a></span>
  </footer>
</main>
'''
labels = ["Where it\ncame from", "The fifteen-\nsecond song", "How the\nbody moves", "Moves and\nkey poses", "The frame\nlab", "Credit and\nthe feed"]
mm = {"title": "TikTok\nDance", "centerColor": "#8A122C", "sessions": [
    {"label": labels[k], "href": "courses/" + s[0], "color": s[5],
     "concepts": [{"label": c, "href": "courses/" + s[0]} for c in s[7]]} for k, s in enumerate(S)]}
tail = f'''<script>
window.MINDMAP_DATA = {json.dumps(mm, indent=1, ensure_ascii=False)};
</script>
<script src="assets/mindmap.js?v=1"></script>
<script src="assets/app.js?v=1"></script>
</body>
</html>
'''
(R / "index.html").write_text(head + body + tail)
print("ok")
