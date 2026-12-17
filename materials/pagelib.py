"""Shared page builder. Each session file calls page(...). Content lives in s1.py .. s6.py."""
import html, pathlib, re
from course_cfg import *
R = pathlib.Path(__file__).resolve().parent.parent
U = f"https://phoebefu6.github.io/{REPO}/"
V = 1

# ---------- figures ----------
CLS = dict(H=f"800 12px|{INK}", L=f"600 12px|{INK}", S=f"400 11px|{MUT}", V=f"800 18px|{DEEP}", A=f"700 11px|{DEEP}", B=f"800 11px|{CLAYI}", W="800 12px|#FFFFFF", N=f"400 12px|{MUT}")
def T(k, x, y, s, a="start"):
    return (k, x, y, s, a)
def fig(p, H, aria, title, shapes, texts, note, cap):
    texts = [T("H", 30, 26, title)] + texts + [T("N", 30, H - 12, note)]
    used = {t[0] for t in texts}
    css = "\n".join(f"          .{p}{k} {{ font: {v.split('|')[0]} Inter, sans-serif; fill: {v.split('|')[1]}; }}" for k, v in CLS.items() if k in used)
    tx = "\n".join(f'        <text class="{p}{k}" x="{x:g}" y="{y:g}"' + (f' text-anchor="{a}"' if a != "start" else "") + f'>{html.escape(s, quote=False)}</text>' for k, x, y, s, a in texts)
    seed = sum(map(ord, p)) % 60 + 3
    body = "\n          ".join(shapes).replace("@HC", f"url(#{p}Hc)").replace("@AR", f"url(#{p}Ar)")
    return f'''
    <figure class="zoomable">
      <svg viewBox="0 0 880 {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{html.escape(aria)}">
        <defs>
          <filter id="{p}Sk" x="-3%" y="-3%" width="106%" height="106%"><feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="2" seed="{seed}" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.4" xChannelSelector="R" yChannelSelector="G"/></filter>
          <pattern id="{p}Hc" patternUnits="userSpaceOnUse" width="7" height="7" patternTransform="rotate(-38)"><line x1="0" y1="0" x2="0" y2="7" stroke="{PRI}" stroke-width="1" opacity=".5"/></pattern>
          <marker id="{p}Ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M1 1 L9 5 L1 9" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/></marker>
        </defs>
        <style>
{css}
        </style>

        <g filter="url(#{p}Sk)" fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          {body}
        </g>

{tx}
      </svg>
      <figcaption>🔍 Click to zoom - {cap}</figcaption>
    </figure>
'''
def box(x, y, w, h, fill="#FFFFFF", stroke=None, r=10, rot=0, dash=False):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" fill="{fill}"' + (f' stroke="{stroke}"' if stroke else "")
            + (f' transform="rotate({rot} {x+w/2:g} {y+h/2:g})"' if rot else "") + (' stroke-dasharray="6 5"' if dash else "") + '/>')
def ln(d, stroke=None, w=None, arrow=False, dash=False, fill=None):
    return f'<path d="{d}"' + (f' stroke="{stroke}"' if stroke else "") + (f' stroke-width="{w}"' if w else "") + (' marker-end="@AR"' if arrow else "") + (' stroke-dasharray="5 4"' if dash else "") + (f' fill="{fill}"' if fill else "") + '/>'
from rig import dancer as _dancer
LOOK = dict(ink=INK, top=PRI, leg=SOFT, shoe="#FFFFFF", cap=CLAY, skin=SKIN, floor=FAINT, head=HEAD, flare=FLARE)
ALT = {**LOOK, "top": CLAY, "leg": CLAYS, "cap": PRI}
def D(name, x, y, s=1.0, alt=False, **k):
    return _dancer(name, x, y, s, ALT if alt else LOOK, **k)

# ---------- page blocks ----------
def card(title, mins, body, live=True, open_=False):
    ps = "\n".join("        " + (b if b.startswith("<") else f"<p>{b}</p>") for b in body)
    m = ("live", "Live") if live else ("self", "Self-study")
    return f'''
    <details class="card"{" open" if open_ else ""}>
      <summary><span class="mode {m[0]}">{m[1]}</span>{title}<span class="mini">{mins} min</span><span class="caret">▶</span></summary>
      <div class="body">
{ps}
      </div>
    </details>
'''
def real(t, b): return f'''
    <div class="callout example">
      <span class="ex-pill">Real world</span>
      <p><strong>{t}</strong> {b}</p>
    </div>
'''
def tip(t, b): return f'''
    <div class="callout tip">
      <p><strong>{t}</strong> {b}</p>
    </div>
'''
def part(n, covers, h2, lede, *blocks): return f'''
  <section class="section" id="part-{n}">
    <div class="section-kicker">
      <span class="klabel">Part {n} · covers {covers}</span>
      <h2>{h2}</h2>
      <span class="tag concept">5 min live</span>
    </div>
    <p class="lede">{lede}</p>
{"".join(blocks)}  </section>
'''
def steps(L): return '    <div class="steps">\n' + "\n".join(f'''      <div class="step">
        <p><strong>{t}</strong> {b}</p>
        <div class="prompt-box good"><span class="label">★ Step {i} · {lab}</span>{html.escape(code, quote=False)}</div>
      </div>''' for i, (t, b, lab, code) in enumerate(L, 1)) + "\n    </div>\n"
def demo(h2, lede, figure, st, extra=""): return f'''
  <section class="section" id="demo-1">
    <div class="section-kicker">
      <span class="klabel">Build-along</span>
      <h2>{h2}</h2>
      <span class="tag demo">★ 22 min · everyone builds</span>
    </div>
    <p class="lede">{lede}</p>
{figure}
{steps(st)}{extra}  </section>
'''
LV = {1: "🟢 Foundations", 2: "🟢 Foundations", 3: "🟢 Foundations", 4: "🟡 Core", 5: "🔴 Lab night", 6: "🟠 Deeper"}
def page(n, h1, desc, og, tw, sub, chip, a2, a3, intro, medical, win, body, homework, quiz, covered, cheat, nxt, scripts=""):
    f, title = S[n - 1]
    q = ""
    for i, (qt, opts, ans, why) in enumerate(quiz, 1):
        b = "\n".join(f'      <button class="qopt" type="button">{"ABCD"[k]} · {o}</button>' for k, o in enumerate(opts))
        assert len(opts) == 4
        q += f'''
    <div class="quiz-q" data-answer="{ans}">
      <p class="qtext">{i} · {qt}</p>
{b}
      <p class="qwhy">{why}</p>
    </div>
'''
    cov = "\n".join(f'      <div class="covered-row"><span class="status pill {"solid" if s else "light"}">{"✓" if s else "◐"}</span><span class="name">{a}</span><span class="note">{b}</span></div>' for s, a, b in covered)
    ch = "\n".join(f'      <div class="cheat-item"><b>{a}</b><span>{b}</span></div>' for a, b in cheat)
    hw = "\n".join(f"      <li><strong>{a}</strong> {b}</li>" for a, b in homework)
    assert len(cheat) == 6 and len(homework) == 4
    home = '<a href="../index.html">{}</a>'
    prev = home.format("← Course home") if n == 1 else f'<a href="{S[n-2][0]}">← Prev: {S[n-2][1]}</a>'
    nx = home.format("Course home") if n == 6 else f'<a href="{S[n][0]}">Next: {S[n][1]} →</a>'
    out = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- social:start -->
<meta name="description" content="Session {n} of 6. {desc}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Learn with Phoebe">
<meta property="og:title" content="{title} - learn {NAME} with phoebe">
<meta property="og:description" content="Session {n} of 6. {og}">
<meta property="og:url" content="{U}courses/{f}">
<meta property="og:image" content="{U}assets/og-cover.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title} - learn {NAME} with phoebe">
<meta name="twitter:description" content="Session {n} of 6. {tw}">
<meta name="twitter:image" content="{U}assets/og-cover.png">
<!-- social:end -->
<title>Session {n} · {title} - learn {NAME} with phoebe</title>
<link rel="stylesheet" href="../assets/style.css?v={V}">
</head>
<body>

<div class="toolbar">
  <div class="wrap">
    <span class="crumb"><a href="../index.html">{REPO}</a> / Session {n} of 6</span>
    <button class="btn" id="toggle-all" type="button">Expand all</button>
    <button class="btn primary" id="zoom-toggle" type="button">Projector zoom: off</button>
  </div>
</div>

<header class="masthead">
  <div class="wrap">
    <div class="eyebrow">Learn {TITLE} with Phoebe · Session {n} of 6</div>
    <h1>{h1}</h1>
    <p class="sub">{sub}</p>
    <div class="chip-row">
      <span class="chip level">{LV[n]}</span>
      <span class="chip audience">Complete beginners</span>
      <span class="chip audience">{chip}</span>
      <span class="chip time">45 min</span>
    </div>
    <div class="agenda">
      <span class="a1" style="flex:1">0-3 · Welcome</span>
      <span class="a2" style="flex:4">3-18 · {a2}</span>
      <span class="a3" style="flex:5">18-40 · Build-along: {a3}</span>
      <span class="a4" style="flex:1">40-45 · Q&amp;A</span>
    </div>
  </div>
</header>

<main class="wrap">

  <section class="section" id="intro">
    <div class="section-kicker">
      <span class="klabel">Part 0</span>
      <h2>Where we start</h2>
    </div>
    <p class="lede">{intro}</p>

    <div class="callout tip">
      <p><strong>A guide, not a dance class.</strong> {medical}</p>
    </div>

    <div class="legend">
      <span class="pill">🎫 Clear all three quiz questions to stamp your passport</span>
      <span class="pill">Live = presented in the 45 minutes</span>
      <span class="pill">Self-study = the full depth, after class</span>
      <span class="pill">★ Build-along = do it yourself</span>
    </div>

    <div class="callout win">
      <p><strong>★ What you walk out with tonight.</strong> {win}</p>
    </div>
  </section>
{body}
  <section class="section" id="exercise">
    <div class="section-kicker">
      <span class="klabel">Homework</span>
      <h2>{"Before session " + str(n + 1) if n < 6 else "After session 6"}</h2>
      <span class="tag exercise">20 min</span>
    </div>
    <ol>
{hw}
    </ol>
  </section>

  <section class="section" id="quiz">
    <div class="section-kicker">
      <span class="klabel">Check yourself</span>
      <h2>Three questions</h2>
    </div>
    <p>Clear all three and session {n} gets stamped in your passport.</p>
{q}
    <p class="quiz-score"></p>
  </section>

  <section class="section" id="official">
    <div class="section-kicker">
      <span class="klabel">Sources covered</span>
      <h2>What was read for this session</h2>
    </div>
    <div class="covered">
{cov}
    </div>
  </section>

  <section class="cheat" id="cheatsheet">
    <h3>Session {n} cheat sheet <span>· pin this</span></h3>
    <div class="grid-2">
{ch}
    </div>
  </section>

  <div class="callout next">
    <span class="nx-pill">{"Next session" if n < 6 else "Where next"}</span>
    <p>{nxt}</p>
  </div>

  <footer class="pagefoot">
    <span>Session {n} of 6 · {REPO} · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a></span>
    <span>{prev} &nbsp;·&nbsp; {nx}</span>
  </footer>

</main>

{scripts}<script src="../assets/app.js?v={V}"></script>
</body>
</html>
'''
    assert "—" not in out and "–" not in out, "dash"
    (R / "courses" / f).write_text(out)
    print("wrote", f, len(out.splitlines()), "lines")
