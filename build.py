#!/usr/bin/env python3
"""Builds every public page of vishnuprasadns.com (v2: freelance performance marketing).
Run:  python3 build.py      Every figure on the site lives in the data below; change it here only."""
import datetime, html, json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://vishnuprasadns.com"
NAME = "Vishnuprasad N S"
EMAIL = json.load(open(os.path.join(ROOT, "contact.json")))["email"]
WA = "918075706171"
PHONE = "+91 80757 06171"
LINKEDIN = "https://www.linkedin.com/in/vishnuprasad-ns"
INSTAGRAM = "https://www.instagram.com/vixnue"
BOOKING = ""  # paste a Calendly or Google Calendar booking link here to show "Book a call"
CSS_V, JS_V = 5, 3
YEAR = 2027
TODAY = datetime.date.today().isoformat()
pages = []  # (path, lastmod-worthy) for the sitemap

e = html.escape

# ── FACTS ─────────────────────────────────────────────────────────────────────
STATS = [("₹5 Cr+", "ad spend managed every month"), ("38%", "average drop in cost per lead"),
         ("₹200 Cr+", "client revenue attributed to campaigns"), ("8", "industries, real estate to finance")]

RESULTS = [  # industry, before, after, note
    ("Real estate", "Cost per lead ₹680", "₹195", "60 days, same budget"),
    ("Fashion e-commerce", "Return on ad spend 1.4×", "3.8×", "75 days, same budget"),
    ("Education", "180 leads a month", "540", "90 days, same budget"),
    ("Healthcare", "Traceable revenue 1×", "3.1×", "Same budget"),
    ("Hospitality", "Direct bookings 1×", "2.4×", "90 days, same budget"),
    ("Automotive", "Cost per lead ₹1,900", "₹610", "90 days"),
]

CASES = [
    dict(id="real-estate", meta="Real estate · Residential · Bangalore",
         title="Cost per lead fell from ₹680 to ₹195 in 60 days, on the same budget.",
         before=("Cost per lead before", "₹680"), after=("After 60 days", "₹195"),
         situation="A residential developer spending ₹18 lakh a month on Meta. Cost per lead had crept from ₹310 to ₹680 over six months. Leads were arriving, but the sales team said most were not serious buyers. Targeting was broad, the creatives were generic, and there was no retargeting, no audience segmentation and no qualifying question in the lead form.",
         changed="I rebuilt the campaign structure and separated cold audiences from warm ones. I added a qualifying question to the lead form: budget range and timeline to buy. I rewrote the ad copy to name the specific project and its ready-to-move status, which filtered out window shoppers before they clicked.",
         result="Cost per lead went from ₹680 to ₹195, a 71% drop. The sales team converted three times as many incoming leads. The budget stayed at ₹18 lakh a month."),
    dict(id="education", meta="Education · Professional certification · Mumbai",
         title="Three times the leads from the same budget, by fixing the funnel and not the ads.",
         before=("Leads a month before", "~180"), after=("After 90 days", "~540"),
         situation="An education company selling certification courses, spending ₹8 lakh a month across Meta and Google. Cost per lead was three times the industry benchmark. The team assumed the problem was audience targeting. It was not.",
         changed="The landing page did not match what the ads promised. I rebuilt the page to mirror the ad: outcomes first, pricing later. I separated cold and warm campaigns, so cold traffic saw educational content first and returning visitors saw the offer directly.",
         result="Cost per lead fell 42%. Monthly leads went from about 180 to about 540 on the same ₹8 lakh. The share of leads who became paying students rose from 4% to 9%."),
    dict(id="healthcare", meta="Healthcare · Diagnostic clinics · Multi-city",
         title="Traceable revenue up 3.1×, by fixing attribution before touching a single ad.",
         before=("Traceable digital revenue before", "1×"), after=("After", "3.1×"),
         situation="A multi-city diagnostic clinic spending ₹12 lakh a month across Meta, Google, streaming TV and outdoor. Nobody could see what was working. The marketing head could not tell leadership which channel produced which appointment.",
         changed="Before changing any ad, I rebuilt the tracking: a consistent link-tagging structure, campaign naming, and events tied to real appointment bookings in the clinic's customer system. Once the numbers were visible, one channel turned out to be taking 40% of the budget with almost no traceable conversions. I moved that money to Meta and Google.",
         result="Revenue traceable to digital campaigns rose 3.1× on the same ₹12 lakh. The team now has a weekly dashboard showing cost per appointment by channel and campaign."),
    dict(id="fashion", meta="E-commerce · Fashion, direct to consumer · Delhi NCR",
         title="Return on ad spend went from 1.4× to 3.8× without one extra rupee of budget.",
         before=("Return on ad spend before", "1.4×"), after=("After 75 days", "3.8×"),
         situation="A fashion brand selling direct to customers, spending ₹6 lakh a month on Meta. Return on ad spend had sat at 1.4× for two quarters. The team kept raising spend hoping it would improve. The cost of winning a customer had climbed from ₹520 to ₹1,100. Every rupee went to finding new people; existing customers and warm visitors were ignored.",
         changed="I set aside 30% of the budget for existing customers and returning visitors, who convert at four times the rate of new audiences and cost far less to reach. I rebuilt the new-customer ads around real styling videos in place of polished studio shots, and added product ads for people who left a cart or had bought before.",
         result="Return on ad spend went from 1.4× to 3.8×. The cost of winning a customer fell from ₹1,100 to ₹480. The budget stayed at ₹6 lakh a month."),
    dict(id="hospitality", meta="Hospitality · Resort group · Goa",
         title="Direct bookings from digital up 2.4×, by separating awareness from intent.",
         before=("Direct digital bookings before", "1×"), after=("After 90 days", "2.4×"),
         situation="A boutique resort group spending ₹22 lakh a month across Meta, Google, streaming TV and YouTube. Bookings came in but could not be attributed. The sales team was answering 'just looking' enquiries. Streaming TV and YouTube took 55% of the budget with no clear link to bookings.",
         changed="I gave each channel one job: streaming TV for awareness, Meta and Google for people ready to book. I cut streaming spend by 40% and moved it into Google Search for people actively looking for a resort stay in Goa. I added date range and group size to the enquiry form so the team could see intent at a glance.",
         result="Direct bookings from digital rose 2.4× on the same ₹22 lakh. Booking revenue from digital was up 68% year on year."),
]

SERVICES = [
    dict(slug="meta-ads", name="Meta Ads", nav="Meta Ads", title="Meta Ads management",
         h1="Meta Ads that are run for <em>sales,</em> not for reach.",
         lede="Facebook and Instagram advertising, managed by me personally. I structure the account around who is new and who already knows you, and I judge every ad by what it brings in.",
         short="Facebook and Instagram campaigns built around cold and warm audiences, with lead forms that filter out the wrong people.",
         points=["Account structure that separates new audiences from warm ones", "Lead forms with qualifying questions, so sales time goes to real buyers",
                 "Creative testing, including customer-style video against studio work", "Retargeting and product ads for visitors, cart leavers and past buyers"],
         body=[("What usually goes wrong", "Most Meta accounts I open have the same faults: one broad audience, generic creatives, no retargeting, and a lead form that lets anyone through. The numbers look busy and the sales team complains about lead quality."),
               ("What I do", "I rebuild the structure first. New audiences and warm audiences get their own campaigns, budgets and messages. Lead forms ask the question that separates a buyer from a browser. Then I test creatives in a fixed rhythm and move budget to what earns.")],
         case="real-estate",
         faqs=[("How long before Meta Ads results improve?", "Most accounts show a measurable change within 60 days. Structural faults can show sooner. I give you a realistic range after I have seen the account, not before."),
               ("Do you make the ad creatives too?", "I write the copy and direct the creative tests. If you also want your social media content produced and managed, that is a separate service you can add."),
               ("Can you work with my existing agency or team?", "Yes. Many clients first speak to me while still with an agency. Sometimes the fix is possible inside the current setup, and I will say so.")]),
    dict(slug="google-ads", name="Google Ads", nav="Google Ads", title="Google Ads management",
         h1="Google Ads aimed at people who are <em>ready to buy.</em>",
         lede="Search, YouTube and Performance Max, managed by me personally. Google is where intent shows up, so I spend there on the searches that lead to a sale and cut the ones that do not.",
         short="Search and YouTube campaigns pointed at high-intent demand, with landing pages that keep the promise the ad made.",
         points=["Search campaigns built on intent, with wasted queries removed", "Landing pages that match the ad, outcomes first",
                 "Clear roles for each channel: awareness or direct response, never both", "Conversion tracking tied to real leads, bookings or sales"],
         body=[("What usually goes wrong", "Budgets drift into awareness channels that nobody can connect to a sale, while the searches from people ready to buy are underfunded. Landing pages talk about something different from the ad that sent the visitor."),
               ("What I do", "I give each channel one job and fund it for that job. Money moves into high-intent search. The landing page is rebuilt to mirror the ad. Enquiry forms ask for the detail your sales team needs to judge intent.")],
         case="hospitality",
         faqs=[("Do you manage Google and Meta together?", "Yes, and it is better that way. Budget should move to wherever the next sale is cheapest, and that needs one person looking at both."),
               ("What about LinkedIn, ChatGPT Ads, streaming TV and radio?", "I manage those as well. LinkedIn suits business-to-business offers. Streaming TV, radio and outdoor are awareness channels and I budget them as such."),
               ("Will I own the ad accounts?", "Always. Campaigns run in accounts that belong to you, and you keep full access.")]),
    dict(slug="tracking-attribution", name="Tracking and attribution", nav="Tracking", title="Ad tracking and attribution",
         h1="Know which rupee brought in <em>which sale.</em>",
         lede="Before I change an ad, I make the numbers trustworthy. Tracking that ties every campaign to real leads, bookings and revenue, and a dashboard your leadership can read.",
         short="Clean tracking from ad click to real sale, so budget decisions rest on evidence.",
         points=["One consistent naming and link-tagging structure across all channels", "Events tied to your customer system: leads, appointments, purchases",
                 "A weekly dashboard: cost per result by channel and campaign", "Budget moved from channels that cannot show a return"],
         body=[("Why this comes first", "If you spend across three or four channels without attribution, you cannot tell which campaign produced which lead. Every decision after that is opinion. I fix visibility first because it makes all the later work measurable."),
               ("What I do", "I set up the tagging structure, naming rules and conversion events, and connect them to the system where your leads and sales are recorded. Then I show you, by channel and campaign, what each result costs.")],
         case="healthcare",
         faqs=[("Can I hire you only for tracking and attribution?", "Yes. It works as a fixed-scope project: a review of your setup, a written roadmap and 30 days of implementation."),
               ("Which tools do you use?", "Whatever you already have where possible: Google Analytics, Google Tag Manager, the ad platforms' own conversion tools and your customer system. I add tools only when something cannot be measured without them."),
               ("What will I see at the end?", "A weekly view of cost per lead, booking or sale by channel and campaign, and a clear list of what to fund and what to cut.")]),
    dict(slug="social-media-management", name="Social media management", nav="Social media", title="Social media management",
         h1="Social media you approve <em>before</em> it goes out.",
         lede="I plan and produce the content for your social media accounts. Every creative reaches you for approval in your client login first, and nothing is published until you say yes.",
         short="Monthly content for your social accounts, with every creative approved by you in your client login before it is published.",
         points=["Creatives uploaded to your client login for approval", "One tap to approve, or write the change you want",
                 "Revised versions uploaded again until you are happy", "A monthly record of everything approved, pending and published"],
         body=[("How approvals work", "Each creative is uploaded to your private login. You open it, look at it, and either approve it or ask for a change in your own words. I make the change and upload the new version. You always see what is waiting for you and what has gone out."),
               ("Why it works this way", "Approvals over chat get lost, and nobody remembers which version was final. One place with a clear status for every piece removes that problem for both of us.")],
         case=None,
         faqs=[("Which platforms do you manage?", "Tell me where your customers are on the intro call and I will confirm what I can take on for your business."),
               ("Can I have social media management without ads?", "Yes. It is a separate service, though it works best alongside paid campaigns because the same creative learning feeds both."),
               ("How do I ask for a change?", "Open the creative in your client login, choose 'Request a change' and write what you want different. I upload the revised version for you to approve.")]),
]

STEPS = [("Tell me about your business", "A short form: what you sell, what you spend on ads and what you want to change. I reply within a few hours."),
         ("A 30-minute intro call", "We look at your ad accounts together, live. I tell you what I see and whether I am the right person for it. If I am not, I say so."),
         ("A proposal written for you", "A written plan based on what I found: what I would change first, what I would test, and what I expect at 60 and 90 days."),
         ("Onboarding", "You give me access to the ad accounts you own, and you receive your client login. From then on: weekly updates, a monthly review, and every approval, piece of work and invoice visible to you at any time.")]

PAINS = [("Your agency sends reports, not results", "Every month, a deck full of impressions and reach. Cost per lead keeps creeping up. When you ask why, you hear that the algorithm changed."),
         ("You cannot see where the money leaks", "You spend across three or four channels with no clear attribution. You cannot tell which campaign produced which lead or which ad drove the sale."),
         ("Costs rise while quality drops", "This quarter's cost per lead is higher than last quarter's, and the leads that arrive are not converting. You spend more to get less."),
         ("You already switched once", "New agency, same problems. Discovery took three months, and by the time they were set up you had burned another ₹15 to 20 lakh.")]

QUOTES = [("We'd been with two agencies before Vishnu. Both promised results, both delivered decks. Vishnu walked into our accounts in week one and found three things that were immediately fixable. Cost per lead dropped 40% before we'd even signed a long-term contract. That built trust fast.", "Ravi M.", "Founder, real estate developer · Bangalore"),
          ("What I noticed immediately was that Vishnu talks about attribution before he talks about ads. Most performance marketers want to change your creative before they've even set up proper tracking. He insisted we fix visibility first. That discipline is what made everything else work.", "Priya K.", "Chief marketing officer, education platform · Mumbai")]

FAQS = [("What does a performance marketer do?", "A performance marketer runs paid advertising that is judged by measurable results: leads, bookings, sales and what each one costs. I manage Meta Ads and Google Ads, fix the tracking behind them, and move budget to what earns."),
        ("Who do you work with?", "Businesses spending ₹10 lakh to ₹5 crore a month on paid media, or the equivalent in your currency. Below that, a retained engagement rarely makes sense for either of us. Above it, the work usually needs a team. If you are outside the range, say so in the form and I will answer honestly."),
        ("How does onboarding work?", "Four steps: a short form, a 30-minute intro call where we look at your accounts together, a written proposal, and then onboarding, when you give me access to the accounts you own and receive your client login."),
        ("What does working together look like?", "Two formats. Retained management: I run your accounts month to month, with weekly updates and monthly reviews. Project consulting: a fixed-scope review of your accounts, a roadmap and 30 days of implementation. We decide which fits on the intro call."),
        ("What if I am already with an agency?", "Most clients first speak to me while still with an agency. The intro call tells us both whether switching makes sense. Sometimes the problem can be fixed within your current setup, and I will tell you that."),
        ("How quickly will I see a change?", "Most clients see a measurable improvement within 60 days. Some accounts have faults that are obvious once you look. Others need 90 days of proper testing. I do not promise a number before I have seen your accounts."),
        ("What is the client login?", "A private area of this website for each client. You see creatives waiting for your approval, ask for changes, follow the work done each month and check your invoices. Only you and I can see your account."),
        ("Do you work with businesses outside India?", "Yes. I am based in Kerala, India, and work in English with clients in any time zone. The intro call, reporting and client login work the same way wherever you are."),
        ("Which industries have you worked in?", "Real estate, healthcare, education, e-commerce, hospitality, finance, automotive and more. Attribution, audience structure, creative testing and bidding work the same way across them. The details differ, and I know them.")]

NAV = [("/services/", "Services"), ("/#onboarding", "Onboarding"), ("/work/", "Selected work"), ("/insights/", "Insights"), ("/about/", "About"), ("/client/", "Client login")]


# ── PAGE SHELL ────────────────────────────────────────────────────────────────
PERSON = {"@type": "Person", "@id": SITE + "/#person", "name": NAME, "alternateName": "Vishnu NS",
          "jobTitle": "Performance marketer", "url": SITE + "/",
          "address": {"@type": "PostalAddress", "addressRegion": "Kerala", "addressCountry": "IN"},
          "knowsAbout": ["Performance marketing", "Meta Ads", "Google Ads", "Marketing attribution", "Conversion tracking", "Social media management", "Lead generation"],
          "sameAs": [LINKEDIN, INSTAGRAM]}
BUSINESS = {"@type": "ProfessionalService", "@id": SITE + "/#business", "name": NAME + ", performance marketing",
            "url": SITE + "/", "image": SITE + "/assets/og.jpg", "founder": {"@id": SITE + "/#person"},
            "description": "Independent performance marketing for businesses spending ₹10 lakh to ₹5 crore a month on ads: Meta Ads, Google Ads, tracking and attribution, and social media management.",
            "areaServed": "Worldwide", "telephone": PHONE, "priceRange": "On request",
            "address": {"@type": "PostalAddress", "addressRegion": "Kerala", "addressCountry": "IN"},
            "sameAs": [LINKEDIN, INSTAGRAM]}


def faq_ld(faqs):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def crumbs_ld(trail):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (p, n) in enumerate(trail)]}


def page(path, title, desc, body, graph=(), index=True):
    url = SITE + path
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": NAME, "publisher": {"@id": SITE + "/#person"}},
        PERSON, BUSINESS, *graph]}, ensure_ascii=False)
    cur = ' aria-current="page"'
    links = "".join(f'<a href="{h}"{cur if h == path else ""}>{t}</a>' for h, t in NAV)
    robots = "" if index else '<meta name="robots" content="noindex,nofollow">\n'
    doc = f"""<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
{robots}<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0F172A" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0F172A" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@400;500&display=swap">
<link rel="stylesheet" href="/assets/site.css?v={CSS_V}">
<script>try{{var t=localStorage.getItem('theme');if(t)document.documentElement.setAttribute('data-theme',t)}}catch(e){{}}</script>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="nav"><div class="wrap nav-in">
  <a class="brand" href="/" aria-label="{NAME}, home">Vishnuprasad<i>.</i></a>
  <nav class="nav-links" aria-label="Main">{links}</nav>
  <button class="icon-btn" id="theme" type="button" aria-label="Switch between light and dark"><svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M12 3a9 9 0 0 0 0 18z" fill="currentColor"/></svg></button>
  <a class="btn btn-solid" href="/#start">Work with me</a>
  <button class="icon-btn menu-btn" id="menu-btn" type="button" aria-label="Menu" aria-expanded="false" aria-controls="menu"><span></span></button>
</div></header>
<nav class="menu" id="menu" aria-label="Menu" hidden>{links}<a href="/#start">Work with me</a></nav>
<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap foot-in">
  <div><a class="brand" href="/">Vishnuprasad<i>.</i></a><p>Independent performance marketer.<br>Kerala, India. Working with clients worldwide.</p><p style="margin-top:14px">© {YEAR} {NAME}</p></div>
  <div class="col"><h2>Services</h2>{"".join(f'<a href="/{s["slug"]}/">{s["name"]}</a>' for s in SERVICES)}</div>
  <div class="col"><h2>Site</h2><a href="/work/">Selected work</a><a href="/insights/">Insights</a><a href="/about/">About</a><a href="/client/">Client login</a><a href="/#start">Work with me</a><a href="/freelance-performance-marketer-kerala/">Kerala</a><a href="{LINKEDIN}" rel="me noopener" target="_blank">LinkedIn</a><a href="{INSTAGRAM}" rel="me noopener" target="_blank">Instagram</a><a href="/privacy/">Privacy</a></div>
</div></footer>
<script src="/assets/portal-config.js?v=1" defer></script>
<script src="/assets/forms.js?v=1" defer></script>
<script src="/assets/site.js?v={JS_V}" defer></script>
</body>
</html>
"""
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/404.html" else os.path.join(ROOT, "404.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(doc)
    if index:
        pages.append(path)


# ── SHARED BLOCKS ─────────────────────────────────────────────────────────────
def ledger(rows):
    return '<div class="ledger">' + "".join(
        f'<div class="row rv"><span class="ind">{e(i)}</span><span class="res"><s>{e(b)}</s> → {e(a)}</span><span class="when">{e(n)}</span></div>'
        for i, b, a, n in rows) + "</div>"


def case_html(c, tag="h3"):
    return f"""<article class="case rv" id="{c['id']}">
  <div><p class="meta">{e(c['meta'])}</p><{tag}>{e(c['title'])}</{tag}></div>
  <div class="body"><div><h4>The situation</h4><p>{e(c['situation'])}</p></div><div><h4>What I changed</h4><p>{e(c['changed'])}</p></div><div><h4>The result</h4><p>{e(c['result'])}</p></div></div>
</article>"""


def faq_html(faqs):
    return '<div class="faq">' + "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faqs) + "</div>"


def audit_block(heading='Tell me about <em>your business.</em>'):
    return f"""<section class="section rule" id="start" aria-labelledby="start-h"><div class="wrap split" style="align-items:start">
  <div><p class="lbl">Work with me</p><h2 class="d" id="start-h" style="font-size:clamp(40px,6.4vw,76px);margin-top:16px">{heading}</h2>
    <p class="lede" style="margin-top:22px">A short form. I reply within a few hours, and if it looks like a fit we set up a 30-minute intro call. I take on a small number of clients at a time.</p>
    <div class="contact-list">
      <a href="https://wa.me/{WA}?text=Hi%20Vishnu%2C%20I%20would%20like%20to%20talk%20about%20working%20together." target="_blank" rel="noopener">WhatsApp <span>{PHONE}</span></a>
      <a href="mailto:{EMAIL}?subject=Working%20together">Email <span>{EMAIL}</span></a>
      <a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn <span>vishnuprasad-ns</span></a>{f'<a href="{BOOKING}" target="_blank" rel="noopener">Book a 30-minute call <span>Pick a time</span></a>' if BOOKING else ''}
    </div></div>
  <div class="form-card"><form class="form" id="audit-form" data-vns data-wa="{WA}" data-email="{EMAIL}" novalidate>
    <div class="two"><div class="fg"><label for="f-name">Your name *</label><input type="text" id="f-name" data-name required autocomplete="name"></div>
      <div class="fg"><label for="f-company">Company</label><input type="text" id="f-company" autocomplete="organization"></div></div>
    <div class="two"><div class="fg"><label for="f-email">Work email *</label><input type="email" id="f-email" required autocomplete="email"></div>
      <div class="fg"><label for="f-site">Website</label><input type="text" id="f-site" inputmode="url" autocomplete="url" placeholder="yourcompany.com"></div></div>
    <div class="fg"><label for="f-phone">Phone *</label><div class="phone-row"><select id="f-cc" data-cc aria-label="Country code"></select><input type="tel" id="f-phone" data-phone inputmode="numeric" autocomplete="tel-national" required></div></div>
    <div class="fg"><label for="f-budget">Monthly ad budget *</label><div class="phone-row"><select id="f-cur" aria-label="Currency"><option>INR</option><option>USD</option><option>AED</option><option>GBP</option><option>EUR</option><option>SGD</option><option>AUD</option><option>Other</option></select><input type="text" id="f-budget" required maxlength="40" placeholder="Amount per month"></div></div>
    <div class="fg"><label for="f-need">I need help with *</label><select id="f-need" required><option value="">Select one</option><option>Meta Ads</option><option>Google Ads</option><option>Meta and Google together</option><option>Tracking and attribution</option><option>Social media management</option><option>Not sure yet</option></select></div>
    <div class="fg"><label for="f-problem">What would you like to change? *</label><textarea id="f-problem" required placeholder="What you sell, what you spend, and what you want to be different."></textarea></div>
    <label class="consent"><input type="checkbox" id="f-consent" data-consent required><span>I agree that {NAME} may contact me by phone, WhatsApp or email about this enquiry, as set out in the <a href="/privacy/" target="_blank" rel="noopener">privacy note</a>. *</span></label>
    <p class="err" id="form-err" role="alert" hidden></p>
    <div class="cta-row" style="margin-top:0"><button type="submit" class="btn btn-solid" data-via="whatsapp">Send by WhatsApp →</button><button type="submit" class="btn btn-line" data-via="email">Send by email</button></div>
    <p class="ok-msg" id="form-ok" role="status" hidden>Your message is ready in the app that just opened. Press send there and I will reply within a few hours. If nothing opened, message {PHONE}.</p>
    <p class="note">This opens WhatsApp or your email app with your details filled in. You press send there.</p>
  </form></div>
</div></section>"""


RULES = '<div class="grid g3"><div class="card"><h3>Visibility before changes</h3><p>I fix tracking and attribution before I touch an ad, so every later decision can be measured.</p></div><div class="card"><h3>Your accounts, your data</h3><p>Campaigns run in accounts you own. You keep full access, during and after our work.</p></div><div class="card"><h3>Nothing hidden</h3><p>Weekly updates, monthly reviews, and a client login that shows approvals, work done and invoices.</p></div></div>'

PORTAL_MOCK = """<div class="mock" role="img" aria-label="Example of the client login: three creatives with their approval status, and an invoice marked paid">
  <div class="mock-bar"><i></i><i></i><i></i></div>
  <div class="mock-body">
    <p class="lbl">Waiting for you · 1</p>
    <div class="mock-row"><div class="thumb"></div><div><b>Launch offer, square post</b><span>Instagram · version 2</span></div><span class="pill wait">Needs approval</span></div>
    <p class="lbl" style="margin-top:6px">This month</p>
    <div class="mock-row"><div class="thumb"></div><div><b>Customer story, video</b><span>Meta Ads · version 1</span></div><span class="pill ok">Approved</span></div>
    <div class="mock-row"><div class="thumb"></div><div><b>Festival banner</b><span>Change requested by you</span></div><span class="pill chg">Being revised</span></div>
    <div class="mock-row"><div class="thumb"></div><div><b>Invoice, this month</b><span>Management fee</span></div><span class="pill ok">Paid</span></div>
  </div></div>"""

# ── HOME ──────────────────────────────────────────────────────────────────────
home = f"""
<section class="hero" aria-labelledby="h1"><div class="wrap">
  <p class="avail">Taking 2 new clients</p>
  <h1 class="d" id="h1">Performance marketing, <em>run personally.</em></h1>
  <p class="lede">I'm {NAME}, an independent performance marketer. I plan, run and measure paid advertising for a small number of businesses, and every client can follow the work in a private login.</p>
  <div class="cta-row"><a class="btn btn-solid" href="#start">Work with me →</a><a class="tlink" href="#onboarding">How onboarding works</a></div>
  <p class="cta-note">You work with me directly. No account managers, no handovers.</p>
</div></section>

<section class="section rule" id="services" aria-labelledby="svc-h"><div class="wrap">
  <div class="head"><p class="lbl">Services</p><h2 class="d" id="svc-h">What I do, <em>and nothing else.</em></h2>
    <p>Four things, done properly. I also manage LinkedIn Ads, ChatGPT Ads, streaming TV, radio and outdoor where they earn their place.</p></div>
  <div class="grid g4">{"".join(f'<div class="card rv"><span class="n">0{i + 1}</span><h3>{e(s["name"])}</h3><p>{e(s["short"])}</p><a class="tlink" href="/{s["slug"]}/">How it works →</a></div>' for i, s in enumerate(SERVICES))}</div>
</div></section>

<section class="section alt" id="onboarding" aria-labelledby="pro-h"><div class="wrap">
  <div class="head"><p class="lbl">Onboarding</p><h2 class="d" id="pro-h">Four steps. <em>No surprises.</em></h2>
    <p>From your first message to work you can see.</p></div>
  <div class="steps">{"".join(f'<div class="step rv"><h3>{e(t)}</h3><p>{e(p)}</p></div>' for t, p in STEPS)}</div>
  <p style="margin-top:32px"><a class="btn btn-solid" href="#start">Start with step one →</a></p>
</div></section>

<section class="section" aria-labelledby="por-h"><div class="wrap split">
  <div><p class="lbl">Client login</p><h2 class="d" id="por-h" style="font-size:clamp(36px,6vw,64px);margin-top:16px">You see everything. <em>Always.</em></h2>
    <p class="lede" style="margin-top:20px">Every client gets a private login on this website. No chasing updates over chat, no wondering what you are paying for.</p>
    <ul class="ticks"><li><b>Approvals.</b> Every creative reaches you before it is published.</li><li><b>Change requests.</b> Write what you want different. The new version comes back to you.</li><li><b>Monthly work.</b> What was done, what is pending, month by month.</li><li><b>Payments.</b> Every invoice and whether it is paid.</li></ul>
    <p style="margin-top:26px"><a class="tlink" href="/client/#demo">Try it with sample data →</a></p></div>
  <div class="rv">{PORTAL_MOCK}</div>
</div></section>

<section class="section alt" aria-labelledby="ab-h"><div class="wrap">
  <div class="head"><p class="lbl">How I work</p><h2 class="d" id="ab-h">Three rules I <em>do not break.</em></h2></div>
  {RULES}
  <p style="margin-top:32px"><a class="tlink" href="/about/">About me →</a>&emsp;<a class="tlink" href="/work/">Selected work →</a></p>
</div></section>

<section class="section" aria-labelledby="faq-h"><div class="wrap">
  <div class="head"><p class="lbl">Questions</p><h2 class="d" id="faq-h">What people <em>usually ask.</em></h2></div>
  {faq_html(FAQS)}
</div></section>
{audit_block()}
"""
page("/", f"{NAME} | Freelance Performance Marketer",
     "Independent performance marketer in Kerala, India, working with clients worldwide. Meta Ads, Google Ads, tracking and social media, run personally.",
     home, [faq_ld(FAQS)])

# ── SELECTED WORK ─────────────────────────────────────────────────────────────
page("/work/", f"Selected work | {NAME}",
     "Five pieces of client work in real estate, education, healthcare, e-commerce and hospitality: the situation, what changed and what happened.",
     f"""<section class="p-hero"><div class="wrap"><p class="crumb"><a href="/">Home</a> / Selected work</p>
  <h1 class="d">Selected <em>work.</em></h1>
  <p class="lede">Five engagements, described plainly: the situation, what I changed and what happened. Client names stay private, and I walk through the detail on the intro call.</p></div></section>
<section class="section rule" style="padding-top:0" aria-label="Case studies"><div class="wrap">{"".join(case_html(c, "h2") for c in CASES)}</div></section>
<section class="section alt" aria-labelledby="q-h"><div class="wrap">
  <div class="head"><p class="lbl">Clients</p><h2 class="d" id="q-h">In their <em>own words.</em></h2></div>
  <div class="grid g2">{"".join(f'<figure class="quote"><blockquote>“{e(q)}”</blockquote><figcaption><cite><b>{e(n)}</b>{e(r)}</cite></figcaption></figure>' for q, n, r in QUOTES)}</div>
  <p class="note" style="margin-top:18px">Names abbreviated and details shared with client permission.</p>
</div></section>
{audit_block()}""",
     [crumbs_ld([("/", "Home"), ("/work/", "Selected work")])])

# ── SERVICES ──────────────────────────────────────────────────────────────────
page("/services/", f"Performance marketing services | {NAME}",
     "Meta Ads, Google Ads, tracking and attribution, and social media management, run personally by an independent performance marketer.",
     f"""<section class="p-hero"><div class="wrap"><p class="crumb"><a href="/">Home</a> / Services</p>
  <h1 class="d">Four services. <em>One person</em> accountable.</h1>
  <p class="lede">I take on a small number of clients and do the work myself. Two ways to engage: retained management month to month, or a fixed-scope project with a review, a roadmap and 30 days of implementation.</p></div></section>
<section class="section" style="padding-top:0"><div class="wrap"><div class="grid g2">{"".join(f'<div class="card rv"><span class="n">0{i + 1}</span><h2 class="d" style="font-size:36px;margin-bottom:12px">{e(s["name"])}</h2><p>{e(s["short"])}</p><ul>{"".join(f"<li>{e(p)}</li>" for p in s["points"])}</ul><a class="tlink" href="/{s["slug"]}/">{e(s["name"])} in detail →</a></div>' for i, s in enumerate(SERVICES))}</div></div></section>
{audit_block()}""",
     [crumbs_ld([("/", "Home"), ("/services/", "Services")])])

for s in SERVICES:
    page(f"/{s['slug']}/", f"{s['title']} | {NAME}", s["lede"][:155],
         f"""<section class="p-hero"><div class="wrap"><p class="crumb"><a href="/">Home</a> / <a href="/services/">Services</a> / {e(s['name'])}</p>
  <h1 class="d">{s['h1']}</h1><p class="lede">{e(s['lede'])}</p>
  <div class="cta-row"><a class="btn btn-solid" href="#start">Work with me →</a><a class="tlink" href="/#onboarding">How onboarding works</a></div></div></section>
<section class="section rule"><div class="wrap split" style="align-items:start">
  <div class="prose-block">{"".join(f"<h2>{e(h)}</h2><p>{e(p)}</p>" for h, p in s['body'])}</div>
  <div><p class="lbl">What you get</p><ul class="ticks">{"".join(f"<li>{e(p)}</li>" for p in s['points'])}</ul>{('<div class="rv" style="margin-top:32px">' + PORTAL_MOCK + '</div>') if s['slug'] == 'social-media-management' else ''}</div>
</div></section>
<section class="section alt"><div class="wrap"><div class="head"><p class="lbl">Questions</p><h2 class="d">About {e(s['name'])}.</h2></div>{faq_html(s['faqs'])}</div></section>
{audit_block()}""",
         [{"@type": "Service", "name": s["title"], "serviceType": s["name"], "description": s["lede"], "url": f"{SITE}/{s['slug']}/", "provider": {"@id": SITE + "/#business"}, "areaServed": "Worldwide"},
          faq_ld(s["faqs"]), crumbs_ld([("/", "Home"), ("/services/", "Services"), (f"/{s['slug']}/", s["name"])])])

# ── ABOUT ─────────────────────────────────────────────────────────────────────
page("/about/", f"About {NAME} | Independent performance marketer",
     f"{NAME} is an independent performance marketer from Kerala, India, working across eight industries with clients worldwide.",
     f"""<section class="p-hero"><div class="wrap"><p class="crumb"><a href="/">Home</a> / About</p>
  <h1 class="d">I manage ad spend the way I would manage <em>my own.</em></h1></div></section>
<section class="section" style="padding-top:0"><div class="wrap about solo">
  <div class="prose"><p><strong>{NAME} is an independent performance marketer based in Kerala, India.</strong> I run paid advertising for businesses and am judged by what it brings in: leads, bookings, sales and what each one costs.</p>
  <p>I have spent years inside ad accounts, running them and not writing strategy decks about them. Today I manage <strong>more than ₹5 crore in monthly ad spend</strong> across real estate, healthcare, education, e-commerce and hospitality. At that scale every small decision compounds, and you learn where budgets leak.</p>
  <p>I also manage investor accounts in the stock market and run my own venture. When your own money is at risk, you treat other people's budgets differently.</p>
  <p>I work with a small number of clients at a time, so you get my attention and not a junior account manager's. No padded retainers and no vanity metrics: an honest read on what is happening and what I would do about it.</p>
  <p style="margin-top:28px"><a class="btn btn-solid" href="/#start">Work with me →</a></p></div>
</div></section>
<section class="section alt"><div class="wrap"><div class="head"><p class="lbl">How I work</p><h2 class="d">Three rules I <em>do not break.</em></h2></div>
  {RULES}</div></section>
{audit_block()}""",
     [{"@type": "AboutPage", "url": SITE + "/about/", "mainEntity": {"@id": SITE + "/#person"}}, crumbs_ld([("/", "Home"), ("/about/", "About")])])

# ── INSIGHTS ──────────────────────────────────────────────────────────────────
PUBLISHED = "2027-01-01"
ARTICLES = [
    dict(slug="fix-attribution-before-ads", title="Fix attribution before you touch an ad",
         desc="If you cannot trace a sale back to a campaign, every budget decision is an opinion. Why tracking comes first, and what it looked like for a clinic group.",
         answer="If you cannot say which campaign produced which sale, do not change your ads yet. Fix the tracking first. Every decision you make after that can be measured, and most of the waste becomes visible without any creative work at all.",
         service=("tracking-attribution", "Tracking and attribution"),
         body=[("Why most accounts are flying blind", ["A business that advertises on three or four channels usually has three or four different versions of the truth. Each platform claims credit for the same customer. The monthly report adds those claims together and nobody in the room can say what a booking cost.",
                   "When that is the situation, changing the ads is guessing. A new creative might work, or the numbers might simply move because of how they are counted."]),
               ("What fixing it involves", ["Three things. First, one naming and link-tagging structure across every channel, so a campaign is called the same thing everywhere. Second, conversion events tied to the system where real leads, appointments or orders are recorded, and not only to clicks. Third, one weekly view of cost per result by channel and campaign.",
                   "None of it is glamorous, and it is usually the cheapest work in the whole engagement."]),
               ("What it looked like in practice", ["A multi-city diagnostic clinic group was spending ₹12 lakh a month across Meta, Google, streaming TV and outdoor. The marketing head could not tell leadership which channel produced which appointment.",
                   "I rebuilt the tracking before changing a single ad. Once the numbers were visible, one channel turned out to be taking 40% of the budget with almost no traceable appointments. Moving that money to Meta and Google, on the same total budget, raised the revenue the team could trace to digital campaigns to 3.1 times what it had been."]),
               ("How to check your own account", ["Ask one question: for last month, what did one real sale or booking cost on each channel? If the answer takes more than a few minutes, or differs depending on who you ask, attribution is your first project."])]),
    dict(slug="lead-quality-qualifying-question", title="When leads get expensive and worse at the same time",
         desc="Rising cost per lead and falling lead quality usually share one cause: the ad and the form let everyone in. How one qualifying question changes both.",
         answer="When cost per lead climbs while your sales team complains about lead quality, the cause is usually the same: broad targeting, generic ads and a form that lets anyone through. Narrow who the ad speaks to and add one qualifying question to the form. Both numbers tend to improve together.",
         service=("meta-ads", "Meta Ads"),
         body=[("Why the two problems arrive together", ["An ad written for everyone attracts people who are curious, not people who are buying. They fill the form because it is easy. The platform then learns that these are the people you want and finds more of them.",
                   "So the cost of a lead rises, and the share of leads worth calling falls. Raising the budget at this point buys more of the wrong people."]),
               ("The three changes that matter", ["Separate new audiences from people who already know you, and give each its own campaign, budget and message.",
                   "Say the specific thing in the ad. Naming the actual product, place or condition puts off the people who were never going to buy, before they click.",
                   "Add a question to the lead form that a serious buyer answers easily and a browser does not bother with: a budget range, a timeline, a quantity."]),
               ("What it looked like in practice", ["A residential developer was spending ₹18 lakh a month on Meta. Cost per lead had crept from ₹310 to ₹680 over six months, and the sales team said most leads were not serious.",
                   "I rebuilt the structure, rewrote the ads to name the specific project and its ready-to-move status, and added budget range and timeline to buy to the form. In 60 days the cost per lead was ₹195 on the same budget, and the sales team converted three times as many of the leads it received."]),
               ("A fair warning", ["A qualifying question reduces the number of leads. That is the point. Judge the change by what a sale costs, not by how many forms were filled."])]),
    dict(slug="more-budget-flat-roas", title="More budget will not fix a flat return on ad spend",
         desc="If return on ad spend has been flat for months, spending more usually makes it worse. Where the money should go first, with an example from a fashion brand.",
         answer="If your return on ad spend has been flat for two quarters, spending more will not lift it. Look at where the budget goes. When all of it chases new customers, the cheapest sales you could make, from past buyers and recent visitors, are being ignored.",
         service=("meta-ads", "Meta Ads"),
         body=[("Why scaling a flat account fails", ["Spending more reaches further into audiences who have never heard of you, and those are the most expensive people to convert. The return on each extra rupee falls, so the average drops or at best stays where it was."]),
               ("Where the cheaper sales are", ["People who bought before and people who visited recently already know the product. They convert at a much higher rate and cost far less to reach. An account that spends nothing on them is leaving its easiest revenue untouched.",
                   "A sensible first move is to set aside a fixed share of the budget for them: product ads for people who left a cart, and new arrivals for past customers."]),
               ("Fix the new-customer ads too", ["Polished studio work often loses to real footage of the product in use. It is worth testing one against the other in a fixed rhythm, and letting the results decide which gets the budget."]),
               ("What it looked like in practice", ["A fashion brand selling direct to customers was spending ₹6 lakh a month on Meta. Return on ad spend had sat at 1.4 times for two quarters, and the cost of winning a customer had climbed from ₹520 to ₹1,100.",
                   "I moved 30% of the budget to existing customers and returning visitors, rebuilt the new-customer ads around real styling videos, and added product ads for cart leavers and past buyers. In 75 days return on ad spend was 3.8 times and the cost of winning a customer was ₹480. The budget did not change."])]),
]
page("/insights/", f"Insights on performance marketing | {NAME}",
     "Short, practical notes on paid advertising from an independent performance marketer: attribution, lead quality and return on ad spend.",
     f"""<section class="p-hero"><div class="wrap"><p class="crumb"><a href="/">Home</a> / Insights</p>
  <h1 class="d">Notes from inside <em>ad accounts.</em></h1>
  <p class="lede">Short, practical pieces on what I see most often and what I do about it.</p></div></section>
<section class="section" style="padding-top:0"><div class="wrap"><div class="grid g3">{"".join(f'<div class="card"><h2 class="d" style="font-size:30px;margin-bottom:12px">{e(a["title"])}</h2><p>{e(a["desc"])}</p><a class="tlink" href="/insights/{a["slug"]}/">Read →</a></div>' for a in ARTICLES)}</div></div></section>
{audit_block()}""",
     [crumbs_ld([("/", "Home"), ("/insights/", "Insights")])])
for a in ARTICLES:
    path = f"/insights/{a['slug']}/"
    page(path, f"{a['title']} | {NAME}", a["desc"][:158],
         f"""<article><section class="p-hero"><div class="wrap"><p class="crumb"><a href="/">Home</a> / <a href="/insights/">Insights</a></p>
  <h1 class="d" style="font-size:clamp(38px,6.4vw,72px);max-width:14em">{e(a['title'])}</h1>
  <p class="note" style="margin-top:18px">By <a href="/about/">{NAME}</a> · <time datetime="{PUBLISHED}">1 January 2027</time></p></div></section>
<section class="section" style="padding-top:0"><div class="wrap"><div class="prose-block">
  <p class="lede" style="color:var(--ink)">{e(a['answer'])}</p>
  {"".join(f"<h2>{e(h)}</h2>" + "".join(f"<p>{e(p)}</p>" for p in ps) for h, ps in a['body'])}
  <p style="margin-top:20px">Related service: <a href="/{a['service'][0]}/">{e(a['service'][1])}</a>. More examples in <a href="/work/">selected work</a>.</p>
</div></div></section></article>
{audit_block()}""",
         [{"@type": "Article", "headline": a["title"], "description": a["desc"], "datePublished": PUBLISHED, "dateModified": PUBLISHED, "url": SITE + path,
           "mainEntityOfPage": SITE + path, "image": SITE + "/assets/og.jpg", "author": {"@id": SITE + "/#person"}, "publisher": {"@id": SITE + "/#person"}},
          crumbs_ld([("/", "Home"), ("/insights/", "Insights"), (path, a["title"])])])

# ── LOCATION PAGE ─────────────────────────────────────────────────────────────
KFAQ = [("Where are you based?", "In Kerala, India. I work with businesses across Kerala, the rest of India and abroad."),
        ("Do you only work with Kerala businesses?", "No. Most of the work happens online, so location does not limit it. Being in the same time zone simply makes calls easier for clients in India."),
        ("Which services do you offer as a freelancer?", "Meta Ads, Google Ads, tracking and attribution, and social media management. Each client also gets a private login to follow approvals, monthly work and invoices."),
        ("How do I start?", "Send the short form on this page. I reply within a few hours and, if it looks like a fit, we set up a 30-minute intro call.")]
page("/freelance-performance-marketer-kerala/", f"Freelance Performance Marketer in Kerala | {NAME}",
     f"{NAME} is a freelance performance marketer in Kerala, India. Meta Ads, Google Ads, tracking and social media, run personally.",
     f"""<section class="p-hero"><div class="wrap"><p class="crumb"><a href="/">Home</a> / Kerala</p>
  <h1 class="d">Freelance performance marketer in <em>Kerala.</em></h1>
  <p class="lede">I'm {NAME}, an independent performance marketer based in Kerala, India. I run paid advertising for a small number of businesses here, across India and abroad, and I do the work myself.</p>
  <div class="cta-row"><a class="btn btn-solid" href="#start">Work with me →</a><a class="tlink" href="/#onboarding">How onboarding works</a></div></div></section>
<section class="section rule"><div class="wrap"><div class="head"><p class="lbl">Services</p><h2 class="d">What I can take on.</h2></div>
  <div class="grid g4">{"".join(f'<div class="card"><h3>{e(s["name"])}</h3><p>{e(s["short"])}</p><a class="tlink" href="/{s["slug"]}/">How it works →</a></div>' for s in SERVICES)}</div></div></section>
<section class="section alt"><div class="wrap"><div class="head"><p class="lbl">Why a freelancer</p><h2 class="d">One person, <em>accountable.</em></h2></div>{RULES}</div></section>
<section class="section"><div class="wrap"><div class="head"><p class="lbl">Questions</p><h2 class="d">Working with me from Kerala.</h2></div>{faq_html(KFAQ)}</div></section>
{audit_block()}""",
     [faq_ld(KFAQ), crumbs_ld([("/", "Home"), ("/freelance-performance-marketer-kerala/", "Freelance performance marketer in Kerala")])])

# ── CLIENT LOGIN (the app itself is assets/portal.js) ─────────────────────────
page("/client/", f"Client login | {NAME}", "Private login for clients: approvals, change requests, monthly work and invoices.",
     """<section class="section" style="padding-top:clamp(32px,6vw,64px)"><div class="wrap" id="portal" data-state="loading">
  <noscript><p class="lede">The client login needs JavaScript turned on in your browser.</p></noscript>
  <p class="lbl" id="portal-loading">Loading…</p>
</div></section>
<link rel="stylesheet" href="/assets/portal.css?v=2">
<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/dist/umd/supabase.min.js" defer></script>
<script src="/assets/portal-config.js?v=1" defer></script>
<script src="/assets/portal.js?v=3" defer></script>""", index=False)

# ── PRIVACY ───────────────────────────────────────────────────────────────────
page("/privacy/", f"Privacy note | {NAME}", "What happens to the details you enter on this website, in plain words.",
     f"""<section class="p-hero"><div class="wrap"><p class="crumb"><a href="/">Home</a> / Privacy</p><h1 class="d">Privacy <em>note.</em></h1>
  <p class="lede">What happens to the details you enter on this site, in plain words.</p></div></section>
<section class="section" style="padding-top:0"><div class="wrap"><div class="prose-block">
  <h2>The enquiry form</h2>
  <p><strong>What it asks for.</strong> Your name, company, website, email, phone number, ad budget, what you need help with and your message, so I can reply usefully.</p>
  <p><strong>Where it goes.</strong> Pressing a send button opens WhatsApp or your email app with your details written into a message, and that message is sent only when you press send there. Your details may also be saved in my private database, hosted by Supabase, so that an enquiry is not lost if the message is never sent. Only I can read it.</p>
  <p><strong>What I use it for.</strong> Only to reply to your enquiry and continue that conversation by phone, WhatsApp or email. I do not sell or share your details and I do not add you to a mailing list.</p>
  <h2>The client login</h2>
  <p>Clients sign in with an email address and password. Their account holds the creatives, comments, monthly work records and invoices for their own business. This is stored with Supabase, a hosted database provider, and is visible only to that client and to me. A cookie-like entry in your browser keeps you signed in.</p>
  <h2>Cookies and tracking</h2>
  <p>This site sets no advertising cookies. It remembers your light or dark choice in your own browser. Fonts load from Google Fonts and the site is hosted on GitHub Pages; both see your IP address when a page loads, as any web host does.</p>
  <h2>Removing your details</h2>
  <p>Message me on WhatsApp or by email and I will delete your details from my conversations and records.</p>
  <h2>Contact</h2>
  <p>{NAME}, Kerala, India. <a href="https://wa.me/{WA}" target="_blank" rel="noopener">Message me on WhatsApp</a>.</p>
</div></div></section>""")

# ── 404 AND REDIRECTS FOR OLD ADDRESSES ───────────────────────────────────────
page("/404.html", f"Page not found | {NAME}", "This page does not exist.",
     """<section class="p-hero"><div class="wrap"><p class="lbl">404</p><h1 class="d">This page has <em>moved on.</em></h1>
  <p class="lede">The site was rebuilt and some old addresses no longer exist.</p><div class="cta-row"><a class="btn btn-solid" href="/">Go to the home page</a><a class="tlink" href="/services/">See the services</a></div></div></section>""", index=False)

REDIRECTS = {"performance-marketing": "/", "tools/performance-marketing": "/", "tools": "/", "invest": "/", "apps": "/client/",
             "noxspire": "/", "stock-sense": "/", "dietx": "/", "gym": "/", "punch-edit": "/", "dresser-crab": "/", "tantara": "/", "tools/trading": "/"}
for old, new in REDIRECTS.items():
    d = os.path.join(ROOT, old)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(
        f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><meta name="robots" content="noindex"><link rel="canonical" href="{SITE}{new}"><meta http-equiv="refresh" content="0;url={new}"></head><body><p>This page has moved. <a href="{new}">Continue</a>.</p></body></html>')

# ── ROBOTS, SITEMAP, LLMS.TXT ─────────────────────────────────────────────────
open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /client/\n\nSitemap: {SITE}/sitemap.xml\n")
open(os.path.join(ROOT, "sitemap.xml"), "w").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{SITE}{p}</loc><lastmod>{TODAY}</lastmod></url>\n" for p in pages) + "</urlset>\n")
llms = [f"# {NAME}", "",
        f"> {NAME} is an independent performance marketer based in Kerala, India, working with clients worldwide. He manages more than ₹5 crore in monthly ad spend across eight industries, for businesses spending ₹10 lakh to ₹5 crore a month on paid media.", "",
        "## Services", *[f"- [{s['name']}]({SITE}/{s['slug']}/): {s['short']}" for s in SERVICES], "",
        "## Selected work", f"- [Five client engagements, names private]({SITE}/work/)", "",
        "## Insights", *[f"- [{a['title']}]({SITE}/insights/{a['slug']}/): {a['desc']}" for a in ARTICLES], "",
        "## How to engage", "- Onboarding: a short form, a 30-minute intro call, a written proposal, then access and a client login.",
        "- Retained management month to month, or a fixed-scope project (review, roadmap, 30 days of implementation).",
        "- Every client gets a private login showing approvals, change requests, monthly work and invoices.", "",
        "## Questions and answers", *[f"- **{q}** {a}" for q, a in FAQS], "",
        "## Contact", f"- WhatsApp: {PHONE}", f"- [Work with me]({SITE}/#start)", f"- [LinkedIn]({LINKEDIN})", ""]
open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8").write("\n".join(llms))
print(f"built {len(pages)} indexed pages, {len(REDIRECTS)} redirects")
