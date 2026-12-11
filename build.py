#!/usr/bin/env python3
"""Generates the hub pages (home, tools). Run: python3 build.py
The performance-marketing page is hand-written and not touched here.
To add a tool or project page, add an entry to TOOLS and re-run."""
import html, json, os, re

SITE = "https://vishnuprasadns.com"
WA = "https://wa.me/918075706171?text=Hi+Vishnu%2C+I+came+across+your+website."
LINKEDIN = "https://www.linkedin.com/in/vishnuprasad-ns"
INSTAGRAM = "https://instagram.com/vixnue"
EMAIL = "vishnuprasadekm2@gmail.com"

TOOLS = [
    dict(
        slug="trading",
        name="Trading tool",
        status="build",
        one="A trading tool built around rules, not gut feel. I'm building it for my own use first.",
        what="Alongside ad accounts, I manage money in the stock market. This tool is for that work: it turns the way I pick, size and exit trades into written rules I can check before any money moves. I'm its first user, so it has to earn its place in my own routine.",
        why="Markets punish decisions made on a feeling, the same way ad accounts do. Writing my process down as a tool forces me to be exact about it, and shows me quickly where I'm fooling myself.",
    ),
    dict(
        slug="performance-marketing",
        name="Performance marketing tool",
        status="build",
        one="A tool for finding where an ad budget is leaking, shaped by running accounts every day.",
        what="I manage ₹5 Cr+ in monthly ad spend across Meta, Google and ChatGPT Ads. The same questions come up in every account: where is the money leaking, which leads are real, what changed this week. This tool is my way of answering them the same way every time, instead of by hand.",
        why="The best tools I use were built by people who do the job. I do this job daily, so I'm building the one I wish I had.",
    ),
]

STATUS = {"live": ("live", "Open for clients"), "build": ("build", "In build")}

# Reuse the icon paths already defined on the performance-marketing page.
_pm = open("performance-marketing/index.html", encoding="utf-8").read()
ICON = {k: re.search(r'<symbol id="ico-%s"[^>]*>(.*?)</symbol>' % k, _pm).group(1) for k in ("wa", "li", "ig")}
ICON["mail"] = '<path d="M2 5.5A2.5 2.5 0 014.5 3h15A2.5 2.5 0 0122 5.5v13a2.5 2.5 0 01-2.5 2.5h-15A2.5 2.5 0 012 18.5v-13zm2.4.3l7.6 6.1 7.6-6.1H4.4zM20 7.9l-7.4 5.9a1 1 0 01-1.2 0L4 7.9v10.6c0 .3.2.5.5.5h15c.3 0 .5-.2.5-.5V7.9z"/>'


def icon(k):
    return '<svg viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % ICON[k]


def page(path, title, desc, body, current=""):
    url = SITE + path
    person = {
        "@context": "https://schema.org", "@type": "Person", "@id": SITE + "/#vishnu-ns",
        "name": "Vishnuprasad N S", "alternateName": "Vishnu NS", "url": SITE + "/",
        "jobTitle": "Entrepreneur and performance marketer",
        "sameAs": [LINKEDIN, INSTAGRAM],
    }

    def cur(p):
        return ' aria-current="page"' if p == current else ""

    out = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/hero-light.webp">
<meta name="twitter:card" content="summary_large_image">
<script>document.documentElement.className='js';try{{document.documentElement.dataset.theme=localStorage.getItem('vns-t')||'light'}}catch(e){{document.documentElement.dataset.theme='light'}}</script>
<script type="application/ld+json">{json.dumps(person, ensure_ascii=False)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@600;700;800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>
<header class="nav">
  <div class="wrap nav-in">
    <a class="logo" href="/" aria-label="Vishnu, home">Vishnu<em>.</em></a>
    <nav class="nav-links" aria-label="Main">
      <a href="/performance-marketing/">Marketing</a>
      <a href="/tools/"{cur("tools")}>Tools</a>
      <a class="opt" href="/#contact">Contact</a>
    </nav>
    <button id="theme-btn" class="theme-btn" aria-label="Switch colour theme">Dark</button>
  </div>
</header>
<main>
{body}
</main>
<footer class="footer">
  <div class="wrap footer-in">
    <a class="logo" href="/">Vishnu<em>.</em></a>
    <nav aria-label="Footer">
      <a href="/">Home</a>
      <a href="/performance-marketing/">Performance marketing</a>
      <a href="/tools/">Tools</a>
      <a href="/#contact">Contact</a>
      <a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a>
      <a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>
    </nav>
    <small>© 2026 Vishnuprasad N S</small>
  </div>
</footer>
<script src="/assets/site.js" defer></script>
</body>
</html>
"""
    target = "." + path + "index.html"
    os.makedirs(os.path.dirname(target), exist_ok=True)
    open(target, "w", encoding="utf-8").write(out)
    print("wrote", target)


def chip(status):
    cls, text = STATUS[status]
    return f'<span class="chip {cls}">{text}</span>'


def work_card(n, href, name, status, text, go):
    return f"""      <a class="work-card rv" style="--i:{n}" href="{href}">
        <span class="work-n">{n:02d}</span>
        <div class="work-top"><h3>{name}</h3>{chip(status)}</div>
        <p>{text}</p>
        <span class="work-go">{go} →</span>
      </a>"""


PHOTO = """<img class="photo-light" src="/assets/hero-light.webp" alt="Vishnuprasad N S" width="1344" height="756">
          <img class="photo-dark" src="/assets/hero-dark.webp" alt="Vishnuprasad N S" width="1344" height="756" loading="lazy">"""

# ── HOME ──
cards = [work_card(1, "/performance-marketing/", "Performance marketing", "live",
                   "Paid advertising for businesses that want returns, not reports. Meta, Google and ChatGPT Ads, run the way I'd run my own money.",
                   "See results and how I work")]
for i, t in enumerate(TOOLS, start=2):
    cards.append(work_card(i, f"/tools/{t['slug']}/", t["name"], t["status"], t["one"], "Read the build log"))

home = f"""  <section class="hero wrap" aria-label="Introduction">
    <div class="hero-grid">
      <div>
        <div class="hero-eyebrow"><span class="lbl">Entrepreneur · Building in public</span></div>
        <h1 class="d">I'm Vishnu. I run ads, build tools, and <em>document all of it.</em></h1>
        <p class="hero-sub">Performance marketing is my trade. Building my own products is the bet. <strong>This site is where both get written down</strong>: what I'm working on, what's working, and what isn't.</p>
        <div class="hero-cta">
          <a class="btn btn-accent" href="#work">See what I'm building →</a>
          <a class="btn btn-outline" href="{INSTAGRAM}" target="_blank" rel="noopener">Follow @vixnue</a>
        </div>
      </div>
      <div class="photo-card">
        <div class="frame">
          {PHOTO}
        </div>
        <div class="cap">
          <div><div class="name">Vishnuprasad N S</div><div class="role">Entrepreneur · Performance marketer</div></div>
          {chip("live")}
        </div>
      </div>
    </div>
  </section>

  <section class="section sep" id="work" aria-labelledby="work-h">
    <div class="wrap">
      <div class="section-head">
        <span class="lbl">What I'm working on</span>
        <h2 class="d" id="work-h">One trade. Several bets.</h2>
        <p>Each one has its own page. Client work is live today; the tools are being built in the open, and their pages fill up as the work happens.</p>
      </div>
      <div class="work">
{chr(10).join(cards)}
      </div>
    </div>
  </section>

  <section class="section sep" id="about" aria-labelledby="about-h">
    <div class="wrap">
      <div class="section-head">
        <span class="lbl">About</span>
        <h2 class="d" id="about-h">Who I am.</h2>
      </div>
      <div class="two-col">
        <div class="prose">
          <p class="rv">I'm <strong>Vishnuprasad N S</strong>. Most people call me Vishnu. I've spent years inside ad accounts, running them rather than writing decks about them. Today I manage <strong>₹5 Cr+ in monthly ad spend</strong> across real estate, healthcare, education, e-commerce and hospitality.</p>
          <p class="rv" style="--i:1">I also manage investor accounts in the stock market and run my own venture. Having my own money at risk changed how I treat other people's budgets: <strong>I trust numbers over opinions</strong>, and I optimise for returns, not reports.</p>
          <p class="rv" style="--i:1">Now I'm pointing that habit at my own ideas, building the tools I need myself. I'd rather ship something small and real than talk about something big.</p>
          <p class="rv" style="--i:2">I build in public. This site is the long version: one page per thing I'm working on. Instagram is the short version, as it happens.</p>
        </div>
        <div class="facts">
          <div class="fact wide rv"><b>Meta · Google · ChatGPT</b><span>Ad platforms I run</span></div>
          <div class="fact rv" style="--i:1"><b>₹5 Cr+</b><span>Ad spend managed monthly</span></div>
          <div class="fact rv" style="--i:1"><b>{len(TOOLS)} tools</b><span>Currently in build</span></div>
          <div class="fact rv" style="--i:2"><b>@vixnue</b><span>Where the journey is posted</span></div>
          
        </div>
      </div>
    </div>
  </section>

  <section class="section band" aria-labelledby="follow-h">
    <div class="wrap band-in">
      <div>
        <span class="lbl">The journal</span>
        <h2 class="d" id="follow-h">Follow the build as it happens.</h2>
        <p>Short videos on what I'm making, what I'm learning, and the mistakes along the way. Posted on Instagram first.</p>
      </div>
      <a class="btn btn-accent" href="{INSTAGRAM}" target="_blank" rel="noopener">Follow @vixnue on Instagram →</a>
    </div>
  </section>

  <section class="section" id="contact" aria-labelledby="contact-h">
    <div class="wrap">
      <div class="section-head">
        <span class="lbl">Contact</span>
        <h2 class="d" id="contact-h">Talk to me directly.</h2>
        <p>Ads, tools, or an idea worth building together. WhatsApp gets the fastest reply.</p>
      </div>
      <div class="channels">
        <a class="channel" href="{WA}" target="_blank" rel="noopener">{icon("wa")}<div><small>WhatsApp</small><span>+91 80757 06171</span></div></a>
        <a class="channel" href="mailto:{EMAIL}">{icon("mail")}<div><small>Email</small><span>{EMAIL}</span></div></a>
        <a class="channel" href="{LINKEDIN}" target="_blank" rel="noopener">{icon("li")}<div><small>LinkedIn</small><span>vishnuprasad-ns</span></div></a>
        <a class="channel" href="{INSTAGRAM}" target="_blank" rel="noopener">{icon("ig")}<div><small>Instagram</small><span>@vixnue</span></div></a>
      </div>
    </div>
  </section>"""

page("/", "Vishnuprasad N S — Entrepreneur, performance marketer, builder",
     "Vishnuprasad N S (Vishnu) runs performance marketing for businesses and builds his own tools in public. One page for each thing he's working on.",
     home)

# ── TOOLS INDEX ──
tool_cards = [work_card(i, f"/tools/{t['slug']}/", t["name"], t["status"], t["one"], "Read the build log")
              for i, t in enumerate(TOOLS, start=1)]
page("/tools/", "Tools I'm building — Vishnuprasad N S",
     "The tools Vishnuprasad N S is building in public, each with its own build log.",
     f"""  <section class="hero wrap" aria-label="Tools">
    <a class="crumb" href="/">← Home</a>
    <div class="hero-eyebrow"><span class="lbl">Tools</span></div>
    <h1 class="d">Things I'm building, <em>in the open.</em></h1>
    <p class="hero-sub">Each tool gets its own page: what it is, why I'm building it, and a log of how it's going. Nothing here is finished yet, and the pages say so.</p>
  </section>
  <section class="section sep" aria-label="Tool list">
    <div class="wrap">
      <div class="work">
{chr(10).join(tool_cards)}
      </div>
    </div>
  </section>""", current="tools")

# ── TOOL PAGES ──
for t in TOOLS:
    page(f"/tools/{t['slug']}/", f"{t['name']} — Vishnuprasad N S", t["one"],
         f"""  <section class="hero wrap" aria-label="{t['name']}">
    <a class="crumb" href="/tools/">← All tools</a>
    <div class="hero-eyebrow"><span class="lbl">Tool</span>{chip(t['status'])}</div>
    <h1 class="d tight">{t['name']}</h1>
    <p class="hero-sub">{t['one']}</p>
  </section>
  <section class="section sep" aria-label="About this tool">
    <div class="wrap two-col">
      <div class="prose">
        <span class="lbl">What it is</span>
        <p>{t['what']}</p>
        <span class="lbl" style="margin-top:12px">Why I'm building it</span>
        <p>{t['why']}</p>
      </div>
      <div class="facts" style="grid-template-columns:1fr">
        <div class="fact"><b>In build</b><span>Status</span></div>
        <div class="fact"><b>Myself, first</b><span>Who it's for right now</span></div>
        <div class="fact"><b>Not for sale</b><span>No signup, no pricing yet</span></div>
      </div>
    </div>
  </section>
  <section class="section sep" aria-labelledby="log-h">
    <div class="wrap">
      <div class="section-head">
        <span class="lbl">Build log</span>
        <h2 class="d" id="log-h">How it's going.</h2>
      </div>
      <div class="log-empty">No entries yet. The first one goes up when there's something real to show. Until then, progress is on <a href="{INSTAGRAM}" target="_blank" rel="noopener" style="color:var(--accent);font-weight:600">Instagram @vixnue</a>.</div>
      <div class="hero-cta">
        <a class="btn btn-accent" href="{WA}" target="_blank" rel="noopener">Ask me about it on WhatsApp →</a>
      </div>
    </div>
  </section>""", current="tools")
