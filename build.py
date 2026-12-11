#!/usr/bin/env python3
"""Generates the home page, one page per project, redirects for old URLs,
and sitemap.xml / robots.txt / llms.txt.   Run: python3 build.py

The performance-marketing page is hand-written and not touched here.
To add a project, add an entry to PROJECTS and re-run."""
import html, json, os, re

SITE = "https://vishnuprasadns.com"
WA = "https://wa.me/918075706171?text=Hi+Vishnu%2C+I+came+across+your+website."
LINKEDIN = "https://www.linkedin.com/in/vishnuprasad-ns"
INSTAGRAM = "https://instagram.com/vixnue"
# The contact address is kept in one place: the performance-marketing page.
_m = re.search(r'"email":"([^"]+)"', open("performance-marketing/index.html", encoding="utf-8").read())
CONTACT = _m.group(1) if _m else ""

# status: (dot colour class, label)
PROJECTS = [
    dict(
        slug="performance-marketing", name="Performance Marketing", kind="Consulting",
        status=("live", "Open for clients"), external=True,
        line="Paid advertising for businesses that want returns, not reports.",
    ),
    dict(
        slug="noxspire", name="Noxspire", kind="Software · AI for ads",
        status=("build", "Pre-launch"),
        line="AI for Google Ads and Meta Ads. It audits your accounts and changes nothing until you approve it.",
        desc="Noxspire is an AI performance marketer Vishnuprasad N S is building: it audits Google Ads and Meta Ads accounts and makes changes only when you approve them.",
        meta=[("Type", "Software as a service"), ("For", "Advertisers and agencies"), ("Role", "Founder"), ("Stage", "Pre-launch")],
        what=[
            "Noxspire is the product version of my day job. It connects to a business's Google Ads and Meta Ads accounts, reads them the way I would, and reports what is wasting money.",
            "The rule it is built around: <strong>you approve every change</strong>. It proposes, you decide, and anything it does can be reverted.",
        ],
        features=[
            ("Account audits", "Looks for wasted spend, broken tracking, weak Quality Scores, budget limits, creative fatigue and overlapping audiences."),
            ("An approvals inbox", "Every proposed change waits for a yes or a no. Approved changes can be reverted."),
            ("Ask your account", "Chat with your own ad data in plain language instead of building reports by hand."),
            ("Reports and scheduled audits", "Regular checks and written reports, without someone remembering to run them."),
            ("Built for agencies too", "Multiple accounts and white-label reporting for teams that manage ads for others."),
        ],
        why="I manage ₹5 Cr+ in ad spend every month, and most of the work is the same careful checks repeated across accounts. Noxspire is those checks, written down as software.",
        state="Noxspire is pre-launch. The product is built and is being tested before it touches real ad accounts. It promises no results, and nothing here is a performance claim.",
    ),
    dict(
        slug="stock-sense", name="Stock Sense", kind="Software · Algo trading",
        status=("build", "Private · in testing"),
        line="An algorithmic trading desk for Indian stocks, forex, gold and Bitcoin, built for my own use.",
        desc="Stock Sense is a personal algorithmic trading tool built by Vishnuprasad N S: scanning, backtesting, paper trading and MetaTrader 5 execution across Indian stocks, forex, gold and Bitcoin.",
        meta=[("Type", "Algorithmic trading tool"), ("Markets", "Indian stocks, forex, gold, Bitcoin"), ("Role", "Builder and only user"), ("Stage", "Private, in testing")],
        what=[
            "Stock Sense turns the way I trade into rules a machine can follow. It scans markets, tests strategies against past data, runs them on paper, and can pass orders to a MetaTrader 5 account, including funded prop-firm accounts.",
            "It exists so that every trade has a written reason before any money moves.",
        ],
        features=[
            ("Scanner and strategies", "Scans NSE stocks and runs rule-based strategies for forex, gold and Bitcoin."),
            ("Backtests and year replays", "Every strategy is replayed against history before it is trusted with anything."),
            ("Paper trading first", "Strategies trade on paper until they earn the right to go further."),
            ("Autopilot with a kill switch", "Strategies that under-perform are switched off automatically."),
            ("MetaTrader 5 link", "Connects to an MT5 account and shows how much room is left before the account's risk limits."),
            ("Alerts and a journal", "Telegram and WhatsApp alerts, an activity log, and a journal of every trade."),
        ],
        why="I manage money in the markets as well as in ad accounts. Both punish decisions made on a feeling. Building the tool forces me to be exact about my own process.",
        state="Stock Sense is a personal tool, in testing and mostly paper trading. It is not a product, not open to the public, and nothing on this page is investment advice or a claim about returns.",
    ),
    dict(
        slug="punch-edit", name="Punch Edit", kind="Software · Video editing",
        status=("live", "In personal use"),
        line="My own video editor. Raw clips go in; a finished, captioned video with motion graphics comes out.",
        desc="Punch Edit is the personal video editing tool Vishnuprasad N S built to edit his vlogs: automatic cuts, captions and hand-drawn motion graphics, rendered on his own computer.",
        meta=[("Type", "Video editing tool"), ("For", "Vlogs, reels and shorts"), ("Role", "Builder and only user"), ("Stage", "In use")],
        what=[
            "I post what I'm building on Instagram, and editing was eating the time I wanted to spend building. Punch Edit is my answer: I drop raw talking-to-camera clips in a folder and it returns a finished video.",
            "Everything renders on my own computer. The footage itself is never filtered or graded; the graphics are laid over it.",
        ],
        features=[
            ("Cuts the dead air", "Removes pauses and false starts, so the edit starts from a tight cut."),
            ("Word-by-word captions", "Transcribed on the computer and timed to each spoken word."),
            ("Motion graphics from what I say", "Hook titles, word slams, count-up number cards, checklists and zoom punch-ins, chosen from the script."),
            ("The journal style", "Hand-drawn notes and ink doodles on cream paper with a single red accent. It is the look of my own videos."),
            ("Vlog mode", "Chapter titles, music cut to the beat, and B-roll triggered by spoken keywords."),
            ("Shorts, automatically", "Vertical crops that follow the face, in up to 4K."),
        ],
        why="Good editing is mostly consistency. I wanted every video to look like mine without spending a night on each one.",
        state="Punch Edit is a working personal tool that I use for my own videos on Instagram. It is not released and there is no plan to sell it yet.",
        link=("See it in use on Instagram", INSTAGRAM),
    ),
    dict(
        slug="dresser-crab", name="Dresser Crab", kind="Clothing brand · Streetwear",
        status=("build", "Pre-launch"),
        line="Dress to Blend. Blend to Thieve. Premium oversized streetwear, made in India.",
        desc="Dresser Crab is the premium oversized streetwear brand founded by Vishnuprasad N S. India-first and online-first, built around a heavyweight oversized T-shirt.",
        meta=[("Type", "Clothing brand"), ("Category", "Oversized streetwear"), ("Role", "Founder"), ("Stage", "Pre-launch")],
        what=[
            "The dresser crab decorates its shell with whatever is around it, and disappears in plain sight. The brand takes its name and its idea from that: <strong>identity through what you choose to wear</strong>.",
            "Dresser Crab is premium oversized streetwear, India-first and sold online. It is confident, minimal and a little mysterious, and it does not try to win on being the cheapest.",
        ],
        features=[
            ("One hero product", "A 240 GSM French Terry oversized T-shirt in a custom boxy fit."),
            ("Graphics with a point of view", "Designs drawn from car culture, the gym, gaming, music and street style."),
            ("Made to order", "Printed on demand rather than stockpiled, so designs can change quickly."),
            ("A restrained look", "Ink black, bone white and a single Klein blue, with heavy display type."),
            ("What comes next", "Hoodies, cargos and caps are planned once the T-shirt is right."),
        ],
        why="I've spent years selling other people's products with ads. Dresser Crab is the brand where the product, the story and the marketing are all mine.",
        state="Dresser Crab is pre-launch. The brand and its online store are built; the catalogue and prices are not final.",
    ),
    dict(
        slug="tantara", name="Tantara", kind="Clothing brand · Ethnic wear",
        status=("build", "In build"),
        line="Woven Beyond Time. Indian elegance, thoughtfully reimagined.",
        desc="Tantara is a premium Indian women's ethnic wear brand Vishnuprasad N S is building: contemporary kurta sets cut in six silhouettes.",
        meta=[("Type", "Clothing brand"), ("Category", "Women's ethnic wear"), ("Role", "Brand and online store"), ("Stage", "In build")],
        what=[
            "Tantara is premium Indian women's ethnic wear: contemporary takes on traditional and occasion dressing, for women who care about silhouette and finish.",
            "The brand speaks plainly. It makes no claims it cannot stand behind, and it does not use false urgency to sell.",
        ],
        features=[
            ("Six Silhouette Edits", "Kurta sets cut six ways: Straight, A-line, Angrakha, Panelled, High-Low and Front-Slit."),
            ("Sets of three", "Each is a kurta, a palazzo and a dupatta, designed together."),
            ("A quiet palette", "Champagne Beige, Dusty Rose, Midnight Blue, Sage Green and Heritage Burgundy."),
            ("An editorial store", "Deep plum, warm ivory and antique gold, with generous white space and a calm, assured voice."),
        ],
        why="Ethnic wear online is crowded and loud. Tantara is an attempt at the opposite: fewer pieces, shown properly.",
        state="Tantara is in build. The brand and a prototype of its online store exist; the collection, prices and launch date are not final.",
    ),
]

OLD_URLS = {"/tools/": "/#work", "/tools/trading/": "/stock-sense/", "/tools/performance-marketing/": "/noxspire/"}

MOON = '<svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="7.3"/><path class="half" d="M10 2.7a7.3 7.3 0 010 14.6z"/></svg>'
PERSON = {
    "@type": "Person", "@id": SITE + "/#vishnu-ns", "name": "Vishnuprasad N S", "alternateName": "Vishnu NS",
    "url": SITE + "/", "image": SITE + "/assets/hero-light.webp",
    "jobTitle": "Entrepreneur and performance marketer",
    "knowsAbout": ["Performance marketing", "Meta Ads", "Google Ads", "ChatGPT Ads", "Algorithmic trading", "Streetwear", "Ethnic wear"],
    "sameAs": [LINKEDIN, INSTAGRAM],
}
pages = []


def write(path, text):
    target = "." + path
    os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
    open(target, "w", encoding="utf-8").write(text)
    print("wrote", target)


def page(path, title, desc, body, graph, current=""):
    url = SITE + path
    pages.append(path)
    ld = {"@context": "https://schema.org", "@graph": [PERSON] + graph}
    cur = lambda p: ' aria-current="page"' if p == current else ""
    write(path + "index.html", f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="author" content="Vishnuprasad N S">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Vishnuprasad N S">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/hero-light.webp">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F7F4EF">
<script>document.documentElement.className='js';try{{document.documentElement.dataset.theme=localStorage.getItem('vns-t')||'light'}}catch(e){{document.documentElement.dataset.theme='light'}}</script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400&family=Inter:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css?v=3">
</head>
<body>
<header class="nav">
  <div class="wrap nav-in">
    <a class="logo" href="/" aria-label="Vishnuprasad N S, home">Vishnu<em>.</em></a>
    <nav class="nav-links" aria-label="Main">
      <a href="/#work"{cur("work")}>Work</a>
      <a class="opt" href="/#about">About</a>
      <a href="/#contact">Contact</a>
    </nav>
    <button id="theme-btn" class="theme-btn" aria-label="Dark theme" aria-pressed="false">{MOON}</button>
  </div>
</header>
<main>
{body}
</main>
<footer class="footer">
  <div class="wrap footer-in">
    <a class="logo" href="/">Vishnu<em>.</em></a>
    <nav aria-label="Footer">
      <a href="/#work">Work</a>
      <a href="/#about">About</a>
      <a href="/#contact">Contact</a>
      <a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a>
      <a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>
    </nav>
    <small>© 2026 Vishnuprasad N S</small>
  </div>
</footer>
<script src="/assets/site.js?v=3" defer></script>
</body>
</html>
""")


def status(s):
    return f'<span class="status {s[0]}">{s[1]}</span>'


PHOTO = """<img class="photo-light" src="/assets/hero-light.webp" alt="Portrait of Vishnuprasad N S" width="1344" height="756">
        <img class="photo-dark" src="/assets/hero-dark.webp" alt="Portrait of Vishnuprasad N S" width="1344" height="756" loading="lazy">"""

# ── HOME ──
rows = "\n".join(f"""      <a class="row rv" style="--i:{i}" href="/{p['slug']}/">
        <span class="row-n">{i:02d}</span>
        <span class="row-name">{p['name']}</span>
        <span class="row-meta"><span class="row-kind">{p['kind']}</span>{status(p['status'])}</span>
        <span class="row-arrow" aria-hidden="true">→</span>
      </a>""" for i, p in enumerate(PROJECTS, start=1))

mail_row = (f'<a class="channel" href="mailto:{CONTACT}"><small class="lbl">Email</small><span>{CONTACT}</span><i aria-hidden="true">→</i></a>'
            if CONTACT else "")

home = f"""  <section class="hero wrap" aria-label="Introduction">
    <div class="hero-top">
      <span class="lbl">Vishnuprasad N S</span>
      <span class="lbl">Entrepreneur · India</span>
    </div>
    <h1 class="d">Marketer, builder, <em>founder.</em></h1>
    <div class="hero-foot">
      <p class="hero-sub">I'm Vishnu. I manage <strong>₹5 Cr+ a month in advertising</strong> for clients, and I build my own software and clothing brands alongside it. This site is the record of all of it.</p>
      <div class="cta">
        <a class="btn btn-solid" href="#work">View the work</a>
        <a class="btn btn-line" href="{INSTAGRAM}" target="_blank" rel="noopener">@vixnue</a>
      </div>
    </div>
  </section>

  <figure class="portrait wrap">
    <div class="frame">
        {PHOTO}
    </div>
    <figcaption><span class="lbl">Vishnuprasad N S</span>{status(("live", "Open for new ad clients"))}</figcaption>
  </figure>

  <section class="section" id="work" aria-labelledby="work-h">
    <div class="wrap">
      <div class="section-head">
        <span class="lbl">Index · {len(PROJECTS):02d} projects</span>
        <h2 class="d" id="work-h">One trade, <em>several bets.</em></h2>
        <p>Client work pays for the experiments. Three pieces of software and two clothing brands, each with a page of its own.</p>
      </div>
      <div class="index">
{rows}
      </div>
    </div>
  </section>

  <section class="section rule" id="about" aria-labelledby="about-h">
    <div class="wrap">
      <span class="lbl" id="about-h">About</span>
      <div class="split" style="margin-top:28px">
        <p class="quote rv">I trust numbers over opinions, and I optimise for <em>returns, not reports.</em></p>
        <div class="prose">
          <p class="rv">I'm <strong>Vishnuprasad N S</strong>. Most people call me Vishnu. I've spent years inside ad accounts, running them rather than writing decks about them. Today I manage ₹5 Cr+ in monthly ad spend across real estate, healthcare, education, e-commerce and hospitality.</p>
          <p class="rv" style="--i:1">I also manage investor accounts in the stock market and run my own ventures. Having my own money at risk changed how I treat other people's budgets.</p>
          <p class="rv" style="--i:2">Now I'm pointing that habit at my own ideas: software I need myself, and brands I'd want to wear. I build in public. This site is the long version; Instagram is the short one.</p>
        </div>
      </div>
      <div class="figures">
        <div class="figure rv"><b>₹5 Cr+</b><span>Ad spend managed monthly</span></div>
        <div class="figure rv" style="--i:1"><b>3</b><span>Software products in build</span></div>
        <div class="figure rv" style="--i:2"><b>2</b><span>Clothing brands</span></div>
        <div class="figure rv" style="--i:3"><b>@vixnue</b><span>Where the build is posted</span></div>
      </div>
    </div>
  </section>

  <section class="section rule contact" id="contact" aria-labelledby="contact-h">
    <div class="wrap">
      <span class="lbl">Contact</span>
      <h2 class="d" id="contact-h" style="margin-top:20px">Let's <em>talk.</em></h2>
      <div class="channels">
        <a class="channel" href="{WA}" target="_blank" rel="noopener"><small class="lbl">WhatsApp</small><span>+91 80757 06171</span><i aria-hidden="true">→</i></a>
        {mail_row}
        <a class="channel" href="{INSTAGRAM}" target="_blank" rel="noopener"><small class="lbl">Instagram</small><span>@vixnue</span><i aria-hidden="true">→</i></a>
        <a class="channel" href="{LINKEDIN}" target="_blank" rel="noopener"><small class="lbl">LinkedIn</small><span>vishnuprasad-ns</span><i aria-hidden="true">→</i></a>
      </div>
    </div>
  </section>"""

page("/", "Vishnuprasad N S — Marketer, builder, founder",
     "Vishnuprasad N S (Vishnu) is a performance marketer and entrepreneur in India. He manages ₹5 Cr+ in monthly ad spend and builds Noxspire, Stock Sense, Punch Edit, Dresser Crab and Tantara.",
     home,
     [{"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "Vishnuprasad N S", "publisher": {"@id": SITE + "/#vishnu-ns"}},
      {"@type": "ItemList", "name": "Projects by Vishnuprasad N S",
       "itemListElement": [{"@type": "ListItem", "position": i, "name": p["name"], "url": f"{SITE}/{p['slug']}/"} for i, p in enumerate(PROJECTS, start=1)]}])

# ── PROJECT PAGES ──
for i, p in enumerate(PROJECTS):
    if p.get("external"):
        pages.append(f"/{p['slug']}/")
        continue
    nxt = PROJECTS[(i + 1) % len(PROJECTS)]
    meta = "\n".join(f'        <div><dt class="lbl">{k}</dt><dd>{v}</dd></div>' for k, v in p["meta"])
    what = "\n".join(f'          <p class="rv">{t}</p>' for t in p["what"])
    feats = "\n".join(f'          <li class="rv"><b>{a}</b><span>{b}</span></li>' for a, b in p["features"])
    link = f'\n          <a class="tlink" href="{p["link"][1]}" target="_blank" rel="noopener" style="justify-self:start">{p["link"][0]} →</a>' if p.get("link") else ""
    kind = "SoftwareApplication" if p["kind"].startswith("Software") else "Brand"
    thing = {"@type": kind, "name": p["name"], "description": p["desc"], "url": f"{SITE}/{p['slug']}/"}
    thing["author" if kind == "SoftwareApplication" else "founder"] = {"@id": SITE + "/#vishnu-ns"}
    if kind == "SoftwareApplication":
        thing["applicationCategory"] = p["kind"].split("· ")[1]
    crumbs = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": p["name"], "item": f"{SITE}/{p['slug']}/"}]}
    page(f"/{p['slug']}/", f"{p['name']} — {p['kind'].split('· ')[-1]} by Vishnuprasad N S", p["desc"], f"""  <section class="p-hero wrap" aria-label="{p['name']}">
    <a class="crumb lbl" href="/#work">← Index <span aria-hidden="true">/</span> {i + 1:02d}</a>
    <div class="p-top"><span class="lbl">{p['kind']}</span>{status(p['status'])}</div>
    <h1 class="d">{p['name']}</h1>
    <p class="p-line">{p['line']}</p>
  </section>

  <div class="wrap">
    <dl class="meta">
{meta}
    </dl>
  </div>

  <section class="section" aria-labelledby="what-h">
    <div class="wrap block">
      <h2 class="lbl" id="what-h">What it is</h2>
      <div class="prose">
{what}
      </div>
    </div>
  </section>

  <section class="section rule" aria-labelledby="feat-h">
    <div class="wrap block">
      <h2 class="lbl" id="feat-h">{'What it does' if kind == 'SoftwareApplication' else 'The brand'}</h2>
      <ul class="list">
{feats}
      </ul>
    </div>
  </section>

  <section class="section rule" aria-labelledby="why-h">
    <div class="wrap block">
      <h2 class="lbl" id="why-h">Why I'm building it</h2>
      <p class="quote rv">{p['why']}</p>
    </div>
  </section>

  <section class="section rule" aria-labelledby="state-h">
    <div class="wrap block">
      <h2 class="lbl" id="state-h">Where it stands</h2>
      <div class="prose">
          <p>{p['state']}</p>
          <p class="note">Progress is posted on <a href="{INSTAGRAM}" target="_blank" rel="noopener" style="border-bottom:1px solid var(--line)">Instagram @vixnue</a> as it happens.</p>{link}
          <a class="tlink" href="{WA}" target="_blank" rel="noopener" style="justify-self:start">Ask me about {p['name']} →</a>
      </div>
    </div>
  </section>

  <section class="rule" aria-label="Next project">
    <div class="wrap next">
      <span class="lbl">Next</span>
      <a href="/{nxt['slug']}/">{nxt['name']} →</a>
    </div>
  </section>""", [thing, crumbs], current="work")

# ── REDIRECTS FOR OLD URLS ──
for old, new in OLD_URLS.items():
    write(old + "index.html", f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Moved</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{SITE}{new}">
<meta http-equiv="refresh" content="0; url={new}"></head>
<body><p><a href="{new}">This page has moved.</a></p></body></html>
""")

# ── SEARCH ENGINES AND AI ASSISTANTS ──
write("/sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
      + "".join(f"  <url><loc>{SITE}{p}</loc></url>\n" for p in pages) + "</urlset>\n")
write("/robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
write("/llms.txt", "# Vishnuprasad N S\n\n"
      "> Vishnuprasad N S (Vishnu) is a performance marketer and entrepreneur in India. He manages ₹5 Cr+ in monthly ad spend "
      "across Meta Ads, Google Ads and ChatGPT Ads, and builds his own software and clothing brands.\n\n## Projects\n\n"
      + "".join(f"- [{p['name']}]({SITE}/{p['slug']}/): {p['line']}\n" for p in PROJECTS)
      + f"\n## Contact\n\n- WhatsApp: +91 80757 06171\n- Instagram: {INSTAGRAM}\n- LinkedIn: {LINKEDIN}\n")
