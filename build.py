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
        status=("build", "Pre-launch · private testing"),
        line="AI for Google Ads and Meta Ads. It audits your accounts and changes nothing until you approve it.",
        desc="Noxspire is an AI performance marketer Vishnuprasad N S is building: it audits Google Ads and Meta Ads accounts and makes changes only when you approve them.",
        meta=[("Type", "Software as a service"), ("For", "Advertisers and agencies"), ("Role", "Founder"), ("Stage", "Pre-launch, in private testing")],
        what=[
            "Noxspire is the product version of my day job. It connects to a business's Google Ads and Meta Ads accounts, reads them the way I would, and reports what is wasting money.",
            "The rule it is built around: <strong>you approve every change</strong>. It proposes, you decide, and anything it does can be reverted.",
        ],
        features=[
            ("Account audits", "Looks for wasted spend, broken tracking, weak Quality Scores, budget limits, creative fatigue and overlapping audiences."),
            ("An approvals inbox", "Every proposed change waits for a yes or a no. Approved changes can be reverted."),
            ("Daily checks", "Campaign health, a daily search-term review and a creative-fatigue check, so problems surface before they cost money."),
            ("Ask your account", "Chat with your own ad data in plain language instead of building reports by hand."),
            ("Reports and scheduled audits", "Regular checks and written reports, without someone remembering to run them."),
            ("Built for agencies too", "Multiple accounts and white-label reporting for teams that manage ads for others."),
        ],
        why="I manage ₹5 Cr+ in ad spend every month, and most of the work is the same careful checks repeated across accounts. Noxspire is those checks, written down as software.",
        shots=[
            ("noxspire-1.jpg", "The front door", "One sentence says what it does: audit the accounts, and change nothing without approval."),
            ("noxspire-2.jpg", "The AI marketer", "Connect Google Ads and Meta Ads. The assistant audits, explains what it found, and waits for a yes."),
            ("noxspire-3.jpg", "Reports a client can read", "An audit becomes a clear report in one click, with an agency's own branding on it."),
            ("noxspire-4.jpg", "Ad copy in minutes", "Describe the product and the audience; get headlines and descriptions sized for each platform."),
        ],
        state="Noxspire is pre-launch. It runs privately on my own computer and reads real Google Ads and Meta Ads accounts that I manage, with every change still waiting for approval. It is not open to other users yet. It promises no results, and nothing here is a performance claim.",
    ),
    dict(
        slug="stock-sense", name="Stock Sense", kind="Software · Algo trading",
        status=("build", "Private · in testing"),
        line="An algorithmic trading desk for Indian stocks, forex, gold and Bitcoin, built for my own use.",
        desc="Stock Sense is an algorithmic trading tool built by Vishnuprasad N S: scanning, backtesting and paper trading across Indian stocks, forex, gold and Bitcoin.",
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
            ("On the phone", "A phone app with in-app alerts and strategy calendars, so the desk can be checked away from the computer."),
        ],
        why="I manage money in the markets as well as in ad accounts. Both punish decisions made on a feeling. Building the tool forces me to be exact about my own process.",
        shots=[
            ("stock-sense-1.jpg", "The dashboard", "Indian indices, currencies and gold along the top. Below it, the account balance, open trades and live signals. Shown here on a demo paper account."),
            ("stock-sense-2.jpg", "Live charts", "Candles from one minute to one month, with moving averages and RSI, and the state of any open trade underneath."),
            ("stock-sense-3.jpg", "Indian stocks", "A live NSE watchlist, and a scan that checks every stock against the tested rules."),
            ("stock-sense-4.jpg", "Forex and gold", "Gold and the major currency pairs, each with a switch that allows or blocks trading in it."),
            ("stock-sense-5.jpg", "Alerts on your phone", "Every trade call and exit goes to Telegram and WhatsApp, with a daily and weekly summary."),
        ],
        state="Stock Sense is a personal tool, in testing. Strategies run on paper first, and live orders sit behind a separate switch for each account. It is not a product, not open to the public, and nothing on this page is investment advice or a claim about returns.",
    ),
    dict(
        slug="dietx", download="soon", name="DietX", kind="Software · Nutrition and training app",
        status=("build", "In build · on my iPhone"),
        line="One app for what you eat, how you train and how your body is changing. For iPhone and Android.",
        desc="DietX is a nutrition, training and body-composition app for iPhone and Android that Vishnuprasad N S is building, with an AI assistant, coaches and a shop.",
        meta=[("Type", "Mobile app"), ("For", "iPhone and Android"), ("Role", "Founder and builder"), ("Stage", "In build, tested on my own phone")],
        what=[
            "DietX is the app I wanted for my own training: food, workouts and body measurements in one place, with a plan built from your goal instead of a generic calorie number.",
            "Your tracking stays on your phone. A photo or a report leaves the device only when you ask the AI to read it. <strong>DietX is a working title</strong>; the app will launch under its own brand name.",
        ],
        features=[
            ("Food logging that is quick", "Indian staples built in, barcode scan, product search, a photo of the plate read by AI, and saved usuals for one-tap logging."),
            ("Fasting", "Timed fasts, full-day and repeating fasts, with a suggested meal for breaking one."),
            ("Training", "Routines, a live workout screen showing your previous numbers, a rest timer, drop sets, timed cardio and personal records."),
            ("Body", "Weigh-ins with a smoothed trend, and body-composition reports read from a photo or PDF of a scan."),
            ("An AI assistant", "Answers questions about training, food and recovery from your own goal and records."),
            ("Coaches and gyms", "A marketplace of coaches you can request sessions from. Gyms can list their own coaches for their members."),
            ("A shop", "A store with partner sellers, a cart and pay-on-delivery orders."),
        ],
        shots_phone=(720, 1564),
        shots=[
            ("dietx-1.jpg", "Today", "Calories left, macros and one-tap shortcuts for logging a meal. Shown on a demo profile."),
            ("dietx-2.jpg", "Food diary", "Log by photo, barcode or voice, with protein tracked meal by meal."),
            ("dietx-3.jpg", "Exercise guide", "Every exercise shows the muscles it works and how to do it."),
            ("dietx-4.jpg", "Body and activity", "Steps, sleep and heart rate beside a smoothed weight trend."),
        ],
        why="I track my own food and training every day, and I kept switching between three apps to do it. DietX is those three in one, built the way I use them.",
        state="DietX is in build. It runs on my own iPhone and is being tested daily. It is not in the App Store or Play Store yet, and online payment, coach payouts, video calls and delivery are not connected. It is not medical advice.",
    ),
    dict(
        slug="gym", download=True, name="Gym App", kind="Software · Gym membership app",
        status=("build", "In build · demo running"),
        line="One app for a gym's members, coaches and front desk: memberships, entry, training and payments.",
        desc="A membership app for a gym, built by Vishnuprasad N S: members, coaches and admins in one app, with plans, invoices, door entry, training and community.",
        meta=[("Type", "Web and mobile app"), ("For", "A gym and its members"), ("Role", "Builder"), ("Stage", "In build, demo running")],
        what=[
            "This is an app I am building for a gym. Members, coaches and the people who run the gym all sign in to the same app and each sees what they need.",
            "It runs in a browser, installs to a phone's home screen, and is packaged for iPhone and Android. The gym's name is kept private here.",
        ],
        features=[
            ("For members", "Membership pass, plans and renewals, GST invoices and receipts, freeze requests, a referral code, visit streaks, training plans, diet log, classes, events and chat."),
            ("For coaches", "Their clients, coaching requests, workout and diet plans, body-composition entries and a public coach profile."),
            ("For the front desk", "Sales with discounts and part payments, collections by month, unpaid invoices, freeze approvals, team and announcements."),
            ("Door entry", "Visits are recorded from the gym's fingerprint device, so attendance needs no manual check-in."),
            ("Money rules built in", "Fees stored before GST, numbered invoices and receipts, and renewals that start the day after the current plan ends."),
            ("Security basics", "Hashed passwords, role checks on every request, sign-in throttling and input validation."),
        ],
        shots_phone=(720, 1560),
        shots=[
            ("gymapp-1.jpg", "Member home", "Days left on the plan, fees due, check-in and today's training. Sample data throughout."),
            ("gymapp-2.jpg", "A workout", "The day's session with sets to log and a how-to for each exercise."),
            ("gymapp-3.jpg", "Coach view", "Coaching requests, the coach's own clients and who is in today."),
            ("gymapp-4.jpg", "Front desk", "Active members, entries today, money collected and fees pending."),
        ],
        why="Most gyms run on a spreadsheet, a billing tool and a WhatsApp group. I wanted to see how much of that one well-made app could replace.",
        state="The gym app is in build. A working demo runs today; it is not in the App Store or Play Store, and it needs permanent hosting before real members use it. Online payment is written but not switched on.",
    ),
    dict(
        slug="punch-edit", name="Punch Edit", kind="Software · Video editing",
        status=("live", "In personal use"),
        line="My own video editor. Raw clips go in; a finished, captioned video with motion graphics comes out.",
        desc="Punch Edit is the video editing tool Vishnuprasad N S built for his vlogs: automatic cuts, captions and hand-drawn motion graphics, rendered on his own computer.",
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
        look="""      <p class="note" style="margin-bottom:28px">Drawn examples of the graphics it adds. These are illustrations, not real footage.</p>
      <div class="mocks">
        <figure class="shot rv"><div class="mock"><div class="m-ring"><i>1</i><b>YEAR</b></div><p class="m-cap"><b>start this</b> year</p></div><figcaption><i>01</i><b>Count-up cards</b><span>A number animates in as it is spoken, with every word captioned in time.</span></figcaption></figure>
        <figure class="shot rv"><div class="mock"><div class="m-cards"><span><i>01</i>Things I'm doing</span><span><i>02</i>What I'm building</span><span class="on"><i>03</i>Glimpse of my life</span></div><p class="m-cap"><b>and a</b> little</p></div><figcaption><i>02</i><b>Chapter cards</b><span>Cards appear as the video lists what it covers, picked up from the script.</span></figcaption></figure>
        <figure class="shot rv"><div class="mock"><div class="m-note"><em>note to self</em><u></u><small>ship it small,<br>ship it real</small></div><p class="m-cap"><b>ship</b> it</p></div><figcaption><i>03</i><b>The journal style</b><span>Hand-drawn paper notes with a single red accent, laid over untouched footage.</span></figcaption></figure>
      </div>""",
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
        shots=[
            ("tantara-1.jpg", "The home page", "The store opens on the line the brand is built around: Indian elegance, thoughtfully reimagined."),
            ("tantara-2.jpg", "Six silhouettes", "The collection is organised by cut, so a customer shops by shape first."),
            ("tantara-3.jpg", "The name", "Tantara comes from the Sanskrit tantu, meaning thread."),
        ],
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


def page(path, title, desc, body, graph, current="", index=True, scripts=""):
    url = SITE + path
    if index:
        pages.append(path)
    robots = "" if index else '<meta name="robots" content="noindex,nofollow">\n'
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
{robots}<meta property="og:type" content="website">
<meta property="og:site_name" content="Vishnuprasad N S">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F7F4EF">
<script>document.documentElement.className='js';try{{document.documentElement.dataset.theme=localStorage.getItem('vns-t')||'light'}}catch(e){{document.documentElement.dataset.theme='light'}}</script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400&family=Inter:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css?v=15">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="nav">
  <div class="wrap nav-in">
    <a class="logo" href="/" aria-label="Vishnuprasad N S, home">Vishnu<em>.</em></a>
    <nav class="nav-links" aria-label="Main">
      <a href="/#work"{cur("work")}>Work</a>
      <a class="opt" href="/#about">About</a>
      <a class="opt" href="/#contact">Contact</a>
      <a class="nav-cta" href="/invest/"{cur("invest")}>Invest</a>
    </nav>
    <button id="theme-btn" class="theme-btn" aria-label="Dark theme" aria-pressed="false">{MOON}</button>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="footer">
  <div class="wrap footer-in">
    <a class="logo" href="/">Vishnu<em>.</em></a>
    <nav aria-label="Footer">
      <a href="/#work">Work</a>
      <a href="/invest/">Invest</a>
      <a href="/#about">About</a>
      <a href="/#contact">Contact</a>
      <a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a>
      <a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>
      <a href="/privacy/">Privacy</a>
    </nav>
    <small>© 2026 Vishnuprasad N S</small>
  </div>
</footer>
<script src="/assets/forms.js?v=1" defer></script>
<script src="/assets/site.js?v=11" defer></script>{scripts}
</body>
</html>
""")


def status(s):
    return f'<span class="status {s[0]}">{s[1]}</span>'


PHOTO = """<img class="photo-light" src="/assets/hero-light.webp" alt="Portrait of Vishnuprasad N S" width="1344" height="756">
        <img class="photo-dark" src="/assets/hero-dark.webp" alt="Portrait of Vishnuprasad N S" width="1344" height="756" loading="lazy">"""

OWN = [p for p in PROJECTS if not p.get("external") and not p.get("client")]
COUNT = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"][len(OWN)]
for p in OWN:
    p["invest"] = True
NAMES = ", ".join(p["name"] for p in OWN[:-1]) + " and " + OWN[-1]["name"]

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
      {status(("live", "Open to investors"))}
    </div>
    <h1 class="d">I build <em>businesses.</em></h1>
    <div class="hero-foot">
      <p class="hero-sub">I'm Vishnu, 25, from Kerala, India. Advertising is my trade: I manage <strong>₹5 Cr+ a month in ad spend</strong> for clients. Alongside it I build my own software and clothing brands, and I'm looking for investors to back them.</p>
      <div class="cta">
        <a class="btn btn-solid" href="/invest/">Invest with me</a>
        <a class="btn btn-line" href="#work">View the work</a>
      </div>
    </div>
  </section>

  <figure class="portrait wrap">
    <div class="frame">
        {PHOTO}
    </div>
    <figcaption><span class="lbl">Vishnuprasad N S</span>{status(("live", "Open to investors"))}</figcaption>
  </figure>

  <section class="section invite" id="invest" aria-labelledby="invest-h">
    <div class="wrap">
      <span class="lbl">For investors</span>
      <h2 class="d" id="invest-h" style="margin-top:20px">Invest in what <em>I'm building.</em></h2>
      <p>I'm looking for investors for my products and the ideas behind them. Back one that already exists, or bring an idea of your own and I'll build it with you.</p>
      <div class="ways">
        <a class="way rv" href="/invest/?as=investor#enquire" data-pick="An investor"><i>01</i><b>Invest in what I'm building</b><span>All {COUNT} of my products are open to the right backers: {NAMES}. Each has its own page below.</span><u>I want to invest →</u></a>
        <a class="way rv" style="--i:1" href="/invest/?as=idea#enquire" data-pick="Someone with an idea to build"><i>02</i><b>Bring an idea, build it with me</b><span>You bring the idea and the capital. I bring the product, the brand and the marketing.</span><u>I have an idea →</u></a>
      </div>
      <a class="tlink" href="/invest/" style="display:inline-block;margin-top:28px">How it works →</a>
    </div>
  </section>

  <section class="section rule" id="work" aria-labelledby="work-h">
    <div class="wrap">
      <div class="section-head">
        <span class="lbl">Index · {len(PROJECTS):02d} projects</span>
        <h2 class="d" id="work-h">One trade, <em>several bets.</em></h2>
        <p>Client work pays for the experiments. Five pieces of software and two clothing brands, each with a page of its own.</p>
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
        <p class="quote rv">I've always wanted to build something, and I've never been satisfied with <em>enough.</em></p>
        <div class="prose">
          <p class="rv">I'm <strong>Vishnuprasad N S</strong>, a 25-year-old from Kerala, India. Most people call me Vishnu.</p>
          <p class="rv" style="--i:1">I couldn't settle for an ordinary path, so I made my own. I manage ₹5 Cr+ a month in ad spend for clients across real estate, healthcare, education, e-commerce and hospitality, and I build my own products alongside it.</p>
          <p class="rv" style="--i:2">Every one of them started as something I wanted to exist: software I need myself, and brands I'd want to wear. I build in public. This site is the long version; Instagram is the short one.</p>
        </div>
      </div>
      <h3 class="lbl" style="margin-top:56px">What I do</h3>
      <ul class="list" style="margin-top:18px">
        <li class="rv"><b>I run ads</b><span>₹5 Cr+ a month in ad spend on Google and Meta, managed for clients.</span></li>
        <li class="rv"><b>I build software</b><span>Noxspire for advertising, Stock Sense for trading, Punch Edit for video.</span></li>
        <li class="rv"><b>I build brands</b><span>Dresser Crab in streetwear and Tantara in ethnic wear.</span></li>
        <li class="rv"><b>I model</b><span>I work in front of the camera as well as behind the product.</span></li>
        <li class="rv"><b>I document all of it</b><span>The wins and the mistakes go on Instagram at @vixnue as they happen.</span></li>
      </ul>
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

page("/", "Vishnuprasad N S — Entrepreneur from Kerala, India",
     "Vishnuprasad N S is an entrepreneur from Kerala, India. He manages ₹5 Cr+ a month in ad spend and builds his own software and clothing brands. Open to investors.",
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
    shots = p.get("shots", [])
    tall = p.get("shots_tall")
    phone = p.get("shots_phone")
    figs = "\n".join(
        f'''        <figure class="shot rv{' wide' if tall and n == len(shots) else ''}"><div class="pic"><img src="/assets/shots/{f}" alt="{p['name']}: {t}" width="{phone[0] if phone else 1440}" height="{phone[1] if phone else 760 if f == 'tantara-3.jpg' else 900}" loading="lazy" decoding="async"></div><figcaption><i>{n:02d}</i><b>{t}</b><span>{c}</span></figcaption></figure>'''
        for n, (f, t, c) in enumerate(shots, start=1))
    cls = "shots tall phone" if phone else "shots tall" if tall else ("shots one" if len(shots) == 1 else "shots")
    look = f'''
  <section class="section rule" aria-labelledby="look-h">
    <div class="wrap">
      <div class="section-head">
        <span class="lbl">A look inside</span>
        <h2 class="d" id="look-h">{p['name']}, <em>on screen.</em></h2>
      </div>
      <div class="{cls}">
{figs}
      </div>
    </div>
  </section>
''' if shots else ""
    if p.get("look"):
        look = f'''
  <section class="section rule" aria-labelledby="look-h">
    <div class="wrap">
      <div class="section-head">
        <span class="lbl">A look inside</span>
        <h2 class="d" id="look-h">{p['name']}, <em>on screen.</em></h2>
      </div>
{p['look']}
    </div>
  </section>
'''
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

{look}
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
{f"""          <p>{p['name']} is open to investors.</p>
          <a class="btn btn-solid" href="/invest/?as=investor&amp;in={p['slug']}#enquire" style="justify-self:start">Invest in {p['name']}</a>
""" if p.get("invest") else ""}{f"""          <p>{"A test build is on the way for people I have invited." if p["download"] == "soon" else "A test build is available to people I have invited."} It asks for the password I gave you.</p>
          <a class="btn btn-line" href="/apps/#{p['slug']}" rel="nofollow" style="justify-self:start">Download {p['name']} ↓</a>
""" if p.get("download") else ""}          <a class="tlink" href="{WA}" target="_blank" rel="noopener" style="justify-self:start">Ask me about {p['name']} →</a>
      </div>
    </div>
  </section>

  <section class="rule" aria-label="Next project">
    <div class="wrap next">
      <span class="lbl">Next</span>
      <a href="/{nxt['slug']}/">{nxt['name']} →</a>
    </div>
  </section>""", [thing, crumbs], current="work")

# ── INVEST / PARTNER ──
def items(rows):
    return "\n".join(f'          <li class="rv"><b>{a}</b><span>{c}</span></li>' for a, c in rows)


page("/invest/", "Invest or build with Vishnuprasad N S",
     "Two ways to work with Vishnuprasad N S: invest in the software and brands he is building, or bring your own idea and build it with him.",
     f"""  <section class="p-hero wrap" aria-label="Invest or partner">
    <a class="crumb lbl" href="/">← Home</a>
    <div class="p-top"><span class="lbl">Invest · Partner</span>{status(("live", "Open to conversations"))}</div>
    <h1 class="d">Invest in what <em>I'm building.</em></h1>
    <p class="p-line">I'm looking for investors for my products and the ideas behind them. Or bring your own idea, and I'll build it with you.</p>
  </section>

  <section class="section rule" aria-labelledby="ways-h">
    <div class="wrap">
      <h2 class="lbl" id="ways-h" style="margin-bottom:22px">Two ways in. Choose one.</h2>
      <div class="ways">
        <a class="way rv" href="/invest/?as=investor#enquire" data-pick="An investor"><i>01</i><b>Invest in what I'm building</b><span>All {COUNT} of my products are open to the right backers. Pick one below, or tell me which kind of thing you support.</span><u>I want to invest →</u></a>
        <a class="way rv" style="--i:1" href="/invest/?as=idea#enquire" data-pick="Someone with an idea to build"><i>02</i><b>Bring an idea, build it with me</b><span>You have the idea and the capital. I bring the product, the brand, the marketing and the build. We agree who owns what before any work starts.</span><u>I have an idea →</u></a>
      </div>
    </div>
  </section>

  <section class="section rule" aria-labelledby="open-h">
    <div class="wrap">
      <div class="section-head">
        <span class="lbl">Open to investment · {len(OWN):02d} products</span>
        <h2 class="d" id="open-h">Choose what <em>to back.</em></h2>
        <p>Tap a product to enquire about it. Each one also has a full page under Work.</p>
      </div>
      <div class="index">
{chr(10).join(f"""        <a class="row rv" href="/invest/?as=investor&amp;in={p['slug']}#enquire" data-in="{p['slug']}">
          <span class="row-n">{i:02d}</span>
          <span class="row-name">{p['name']}</span>
          <span class="row-meta"><span class="row-kind">{p['kind']}</span>{status(p['status'])}</span>
          <span class="row-arrow" aria-hidden="true">→</span>
        </a>""" for i, p in enumerate(OWN, start=1))}
      </div>
    </div>
  </section>

  <section class="section rule" aria-labelledby="bring-h">
    <div class="wrap block">
      <h2 class="lbl" id="bring-h">What I bring</h2>
      <ul class="list">
{items([
    ("Marketing that is measured", "I manage ₹5 Cr+ in ad spend every month. A product I'm involved in does not launch without a plan to sell it."),
    ("Software, built fast", "Three working products so far: Noxspire, Stock Sense and Punch Edit. Each has its own page on this site."),
    ("Brands from zero", "Name, story, product and store, taken from nothing to launch-ready for Dresser Crab and Tantara."),
    ("My own name on it", "I build in public and put my name on the result, so you can see the work as it happens."),
])}
      </ul>
    </div>
  </section>

  <section class="section rule" aria-labelledby="how-h">
    <div class="wrap block">
      <h2 class="lbl" id="how-h">How it works</h2>
      <ul class="list">
{items([
    ("A conversation", "A message, then a call. No deck needed. You tell me what you're looking for, and I tell you honestly whether I'm the right person."),
    ("The details, in private", "Numbers, plans and risks are shared one to one, not on a public page."),
    ("Terms on paper", "Nothing moves until it is written down and signed by both of us."),
])}
      </ul>
    </div>
  </section>

  <section class="section rule" id="enquire" aria-labelledby="enq-h">
    <div class="wrap">
      <div class="form-card">
        <span class="lbl">Enquiry form</span>
        <h2 class="d" id="enq-h">Start the <em>conversation.</em></h2>
        <p class="note">Fields marked * are required. I read every message myself and reply personally.</p>
        <form class="form" data-vns data-wa="Hi Vishnu, I'm writing from the Invest page on your website.">
          <div class="field"><label class="lbl" for="i-name">Your name *</label><input id="i-name" name="Name" data-name autocomplete="name" required></div>
          <div class="field"><label class="lbl" for="i-email">Email *</label><input id="i-email" name="Email" type="email" inputmode="email" autocomplete="email" placeholder="you@company.com" required></div>
          <div class="field"><label class="lbl" for="i-phone">Phone number *</label>
            <div class="phone"><select id="i-cc" data-cc aria-label="Country code"></select><input id="i-phone" data-phone type="tel" inputmode="numeric" autocomplete="tel-national" required><input type="hidden" name="Phone"></div></div>
          <div class="field"><label class="lbl" for="i-who">I am *</label>
            <select id="i-who" name="I am" required>
              <option value="">Choose one</option>
              <option data-as="investor">An investor</option>
              <option data-as="idea">Someone with an idea to build</option>
              <option>Something else</option>
            </select></div>
          <div class="field"><label class="lbl" for="i-what">Interested in</label>
            <select id="i-what" name="Interested in">
              <option value="">Not sure yet</option>
{chr(10).join(f'              <option data-in="{p["slug"]}">{p["name"]}</option>' for p in OWN)}
              <option>More than one of them</option>
              <option>My own idea</option>
              <option>Something else</option>
            </select></div>
          <div class="field"><label class="lbl" for="i-msg">Tell me more *</label><textarea id="i-msg" name="Message" placeholder="What you have in mind, in a few lines." required></textarea></div>
          <label class="consent"><input type="checkbox" data-consent required><span>I agree that Vishnuprasad N S may contact me by phone, WhatsApp or email about this enquiry, as set out in the <a href="/privacy/" target="_blank" rel="noopener">privacy note</a>. I understand this is a conversation, not an offer of investment. *</span></label>
          <button class="btn btn-solid" type="submit">Start the conversation →</button>
          <p class="note">This opens WhatsApp with your details filled in. Nothing is sent until you press send there.</p>
          <p class="form-err" role="alert" hidden>Please fill in the highlighted fields.</p>
          <p class="form-ok" role="status" hidden>WhatsApp should now be open with your details. Press send there and I'll reply personally. Didn't open? <a class="wa-link" href="{WA}" target="_blank" rel="noopener">Open WhatsApp</a>.</p>
        </form>
        <p class="fine">This page is an invitation to talk. It is not an offer of shares or securities and not a promise of returns. Early-stage ventures are risky and can lose the money put into them. Any investment would be discussed privately and agreed in writing.</p>
      </div>
    </div>
  </section>""",
     [{"@type": "BreadcrumbList", "itemListElement": [
         {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
         {"@type": "ListItem", "position": 2, "name": "Invest", "item": SITE + "/invest/"}]}],
     current="invest")

# ── PORTFOLIO SLIDESHOW ──
SLIDES = {1: "Cover", 2: "My story", 3: "What I'm building", 4: "The numbers", 7: "Services, end to end", 8: "Creative studio",
          9: "How I measure success", 15: "My AI systems", 16: "How I work", 17: "Your first 30 days", 18: "Ways to work with me",
          19: "Why choose me", 20: "Contact"}
deck = "\n".join(
    f'''        <figure{' class="on"' if k == 0 else ''} data-title="{t}"><img class="photo-light" src="/assets/portfolio/light-{n:02d}.jpg" alt="Portfolio page {k + 1}: {t}" width="1440" height="810"{'' if k == 0 else ' loading="lazy"'} decoding="async"><img class="photo-dark" src="/assets/portfolio/dark-{n:02d}.jpg" alt="Portfolio page {k + 1}: {t}" width="1440" height="810" loading="lazy" decoding="async"></figure>'''
    for k, (n, t) in enumerate(SLIDES.items()))
page("/performance-marketing/portfolio/", "Performance Marketing Portfolio 2026 — Vishnu NS",
     "The 2026 performance marketing portfolio of Vishnuprasad N S: how he works, what he measures, his services and what the first 30 days look like.",
     f"""  <section class="deck-page wrap" aria-label="Portfolio 2026">
    <div class="deck-head">
      <a class="crumb lbl" href="/performance-marketing/">← Performance marketing</a>
      <h1 class="d">Portfolio <em>2026.</em></h1>
    </div>
    <div class="deck" id="deck" tabindex="0" aria-roledescription="slideshow" aria-label="Portfolio pages">
      <div class="deck-stage">
{deck}
      </div>
      <div class="deck-bar">
        <button class="deck-btn" id="deck-prev" type="button" aria-label="Previous page">←</button>
        <div class="deck-info" aria-live="polite"><b id="deck-title">Cover</b><span id="deck-count">1 / {len(SLIDES)}</span></div>
        <button class="deck-btn" id="deck-next" type="button" aria-label="Next page">→</button>
      </div>
      <div class="deck-progress" aria-hidden="true"><i id="deck-fill"></i></div>
    </div>
    <p class="note deck-hint">Tap the arrows or swipe to turn the page. Turn your phone sideways for a larger view.</p>
    <div class="cta" style="margin-top:28px">
      <a class="btn btn-solid" href="/performance-marketing/#audit">Get a free audit</a>
      <a class="btn btn-line" href="/performance-marketing/#results">See client results</a>
    </div>
    <p class="note" style="margin-top:22px">Client case studies are not in this public copy. I walk through them on the audit call.</p>
  </section>
  <script>
  (function () {{
    var deck = document.getElementById('deck'), figs = deck.querySelectorAll('figure'), i = 0;
    var show = function (n) {{
      i = Math.max(0, Math.min(figs.length - 1, n));
      figs.forEach(function (f, k) {{ f.classList.toggle('on', k === i); }});
      [i, i + 1].forEach(function (k) {{ if (figs[k]) figs[k].querySelectorAll('img').forEach(function (m) {{ m.loading = 'eager'; }}); }});
      document.getElementById('deck-title').textContent = figs[i].dataset.title;
      document.getElementById('deck-count').textContent = (i + 1) + ' / ' + figs.length;
      document.getElementById('deck-fill').style.width = ((i + 1) / figs.length * 100) + '%';
      document.getElementById('deck-prev').disabled = i === 0;
      document.getElementById('deck-next').disabled = i === figs.length - 1;
    }};
    document.getElementById('deck-prev').onclick = function () {{ show(i - 1); }};
    document.getElementById('deck-next').onclick = function () {{ show(i + 1); }};
    document.addEventListener('keydown', function (e) {{
      if (e.key === 'ArrowRight') show(i + 1);
      if (e.key === 'ArrowLeft') show(i - 1);
    }});
    var x0 = null, y0 = null;
    deck.addEventListener('touchstart', function (e) {{ if (e.touches.length === 1) {{ x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; }} else x0 = null; }}, {{ passive: true }});
    deck.addEventListener('touchend', function (e) {{
      if (x0 === null) return;
      var dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0;
      if (Math.abs(dx) > 45 && Math.abs(dx) > Math.abs(dy) * 1.5) show(i + (dx < 0 ? 1 : -1));
      x0 = null;
    }}, {{ passive: true }});
    show(0);
  }})();
  </script>""",
     [{"@type": "BreadcrumbList", "itemListElement": [
         {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
         {"@type": "ListItem", "position": 2, "name": "Performance marketing", "item": SITE + "/performance-marketing/"},
         {"@type": "ListItem", "position": 3, "name": "Portfolio", "item": SITE + "/performance-marketing/portfolio/"}]}])

# ── PRIVACY ──
page("/privacy/", "Privacy note — Vishnuprasad N S",
     "How vishnuprasadns.com handles the details you enter in its enquiry forms: nothing is stored by the site, and your message goes to Vishnu on WhatsApp.",
     f"""  <section class="p-hero wrap" aria-label="Privacy note">
    <a class="crumb lbl" href="/">← Home</a>
    <h1 class="d">Privacy <em>note.</em></h1>
    <p class="p-line">What happens to the details you enter on this site, in plain words.</p>
  </section>

  <section class="section rule">
    <div class="wrap block">
      <h2 class="lbl">The short version</h2>
      <ul class="list">
{items([
    ("What the forms ask for", "Your name, email, phone number and your message. They are needed so I can reply to you."),
    ("Where they go", "This website does not store them. Pressing the button opens WhatsApp with your details written into a message, and nothing is sent until you press send there. The message then reaches me, Vishnuprasad N S, on WhatsApp, under WhatsApp's own privacy terms."),
    ("What I use them for", "Only to reply to your enquiry and continue that conversation by phone, WhatsApp or email. I do not sell or share your details, and I do not add you to a mailing list."),
    ("The tick box", "Ticking it means you agree to be contacted about your enquiry. You can ask me to stop at any time."),
    ("Cookies and tracking", "This site sets no advertising or tracking cookies. It remembers your light or dark theme choice in your own browser. Fonts are loaded from Google Fonts, and the site is hosted on GitHub Pages; both see your IP address when a page loads, as any web host does."),
    ("Removing your details", "Message me on WhatsApp or by email and I will delete your details from my conversations and records."),
])}
      </ul>
    </div>
  </section>

  <section class="section rule">
    <div class="wrap block">
      <h2 class="lbl">Contact</h2>
      <div class="prose">
        <p>Vishnuprasad N S, Kerala, India.</p>
        <a class="tlink" href="{WA}" target="_blank" rel="noopener" style="justify-self:start">Message me on WhatsApp →</a>
      </div>
    </div>
  </section>""",
     [{"@type": "BreadcrumbList", "itemListElement": [
         {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
         {"@type": "ListItem", "position": 2, "name": "Privacy", "item": SITE + "/privacy/"}]}])

# ── PRIVATE DOWNLOADS ──
# The files in /apps/data/ are encrypted on my Mac by private/publish-apps.py; this page only decrypts them.
page("/apps/", "Private downloads — Vishnuprasad N S",
     "Password-protected app downloads for invited testers.",
     """  <section class="p-hero wrap" aria-label="Private downloads">
    <a class="crumb lbl" href="/">← Home</a>
    <h1 class="d">Private <em>downloads.</em></h1>
    <p class="p-line">Test builds of apps I am working on, for people I have invited. Enter the password I gave you to see them.</p>
  </section>

  <section class="section rule" id="gate">
    <div class="wrap">
      <div class="form-card">
        <h2 class="d">Enter your <em>password.</em></h2>
        <form class="form" id="unlock" novalidate>
        <div class="field">
          <label class="lbl" for="apps-pw">Password</label>
          <input id="apps-pw" type="password" autocomplete="off" autocapitalize="none" spellcheck="false" required>
        </div>
        <button class="btn btn-solid" type="submit">Unlock downloads →</button>
        <p id="unlock-msg" class="note" role="alert" hidden></p>
        <noscript><p class="form-err">This page needs JavaScript switched on to unlock the downloads.</p></noscript>
        <p class="fine">The files are stored encrypted. Your password is used on your own device to unlock them and is never sent anywhere. No password? Message me and I will send one.</p>
        </form>
      </div>
    </div>
  </section>

  <section class="section rule" id="unlocked" hidden>
    <div class="wrap block">
      <h2 class="lbl" tabindex="-1">Available to you</h2>
      <div class="prose">
        <ul class="apps" id="app-list"></ul>
        <p class="fine">These are test builds, shared privately. Please do not pass the files or the password on.</p>
        <button class="tlink" type="button" id="lock-again" style="justify-self:start">Lock this page again</button>
      </div>
    </div>
  </section>""",
     [{"@type": "BreadcrumbList", "itemListElement": [
         {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
         {"@type": "ListItem", "position": 2, "name": "Private downloads", "item": SITE + "/apps/"}]}],
     index=False, scripts='\n<script src="/assets/apps.js?v=2" defer></script>')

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
      + f"\n## Invest or partner\n\n- [Invest or build with Vishnu]({SITE}/invest/): invest in what he is building, or bring an idea and build it with him.\n"
      + f"\n## Contact\n\n- WhatsApp: +91 80757 06171\n- Instagram: {INSTAGRAM}\n- LinkedIn: {LINKEDIN}\n")
