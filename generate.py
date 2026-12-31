#!/usr/bin/env python3
"""Static generator for Business & Entrepreneurship. Usage: python3 generate.py [base_url]"""
import json, os, sys, html, glob, datetime, re
ROOT=os.path.dirname(os.path.abspath(__file__))
BASE=(sys.argv[1] if len(sys.argv)>1 else "").rstrip("/")
TODAY="2026-12-26"
SITE="Business & Entrepreneurship"
def img(pid,w=1000): return f"https://images.unsplash.com/{pid}?w={w}&q=80&auto=format&fit=crop"
# slug, name, short desc, intro, subtopics, image id, alt
CATS=[
("starting-a-business","Starting a Business","First steps, registration basics, validation and launch planning.","Starting well means testing demand before heavy spending, choosing a legal structure with qualified local advice, and building simple systems for money, customers and delivery from day one. This hub gathers practical first-step guides for founders in the USA, UK, Canada, Australia and beyond, with jurisdiction notes where rules differ.",["Idea validation","Business registration basics","Launch checklists","First customers"],"photo-1507679799987-c73779587ccf","Founder in a suit reviewing plans by a window"),
("entrepreneurship","Entrepreneurship","The mindset, skills and trade-offs behind building something new.","Entrepreneurship is the practice of spotting a problem, assembling resources and accepting uncertainty to create value. These guides explain the skills, decision habits and honest trade-offs involved, without hype or guaranteed outcomes.",["Founder skills","Opportunity spotting","Risk and resilience","Bootstrapping"],"photo-1559136555-9303baea8ebd","Entrepreneurs discussing ideas around a table"),
("business-ideas","Business Ideas","Idea research, evaluation frameworks and niches worth testing.","A good idea is not just exciting, it is testable. Explore idea categories, evaluation criteria and low-cost tests that show whether real customers care before you commit serious money or quit a job.",["Idea evaluation","Local services","Online ideas","Niche research"],"photo-1499750310107-5fef28a66643","Notebook, coffee and laptop during idea planning"),
("startups","Startups","Validation, product-market fit, funding and early growth.","Startups search for a repeatable, scalable business model under uncertainty. This hub covers validation, product-market fit, funding choices and the common failure patterns founders can reduce with evidence and discipline.",["Validation","Product-market fit","Funding","Founder metrics"],"photo-1553877522-43269d4ea984","Startup team planning on sticky notes"),
("business-strategy","Business Strategy","Positioning, business models and competitive choices.","Strategy is choosing where to compete, who to serve and what to say no to. Learn business models, positioning and planning frameworks explained in plain language with practical examples.",["Business models","Positioning","Competitive analysis","Strategic planning"],"photo-1454165804606-c3d57bc86b40","Strategy documents and laptop on a desk"),
("business-planning","Business Planning","Plans, forecasts, checklists and decision documents.","A useful plan is a decision tool, not a decoration. These guides help you write plans, set assumptions, forecast carefully and revisit the numbers as real evidence arrives.",["Business plans","Forecasting","Checklists","Milestones"],"photo-1434030216411-0b793f4b4173","Writing a business plan in a notebook"),
("small-business","Small Business","Owner-operator guidance for local and independent firms.","Small businesses win on trust, service and steady cash flow. Find guidance on customers, pricing, operations and local marketing written for owners who do many jobs at once.",["Local marketing","Pricing","Operations","Customer service"],"photo-1441986300917-64674bd600d8","Small retail shop interior with customers"),
("online-business","Online Business","Building and running a business primarily on the internet.","Online businesses trade rent for reach, but still need a clear offer, traffic, trust and fulfilment. Explore models, tools and the operational basics behind selling and serving customers online.",["Online models","Websites","Digital products","Remote operations"],"photo-1486312338219-ce68d2c6f44d","Person working on a laptop"),
("business-management","Business Management","Systems, processes and day-to-day running of a company.","Management turns goals into routines: clear roles, measurable processes and regular reviews. These guides cover the operating habits that keep a growing business reliable.",["Processes","KPIs","Meetings","Quality"],"photo-1497366216548-37526070297c","Modern office workspace with desks"),
("marketing-sales","Marketing & Sales","Brand, acquisition, retention and honest selling.","Marketing earns attention, sales converts it into revenue, and retention compounds both. Learn channel selection, messaging, pipelines and ethical selling without pressure tactics.",["Branding","Digital marketing","Sales process","Retention"],"photo-1557804506-669a67965ba0","Marketing team reviewing campaign ideas"),
("finance-accounting","Finance & Accounting","Profit, cash flow, pricing and money management basics.","Understanding profit, cash flow and costs is a founder survival skill. These educational guides explain the concepts and calculations, with jurisdiction notes, and are not a substitute for qualified accounting or tax advice.",["Profit","Cash flow","Pricing","Expenses"],"photo-1554224155-6726b3ff858f","Calculator and finance documents on a desk"),
("leadership-management","Leadership & Management","Leading people, hiring and building accountable teams.","Leadership is clarity, consistency and care under pressure. Explore hiring, delegation, feedback and culture practices that help small teams do their best work.",["Hiring","Delegation","Culture","Communication"],"photo-1522071820081-009f0129c71c","Team collaborating around laptops"),
("ecommerce","E-Commerce","Online stores, fulfilment, marketplaces and conversion.","E-commerce success rests on product, traffic, trust and operations. Guides here cover store setup, fulfilment models including dropshipping, and the metrics that matter.",["Online stores","Fulfilment","Conversion","Marketplaces"],"photo-1556742049-0cfed4f6a45d","Customer paying online with a card"),
("digital-entrepreneurship","Digital Entrepreneurship","Creator, SaaS and internet-native ventures.","Digital entrepreneurship builds value with software, content and platforms. Learn how internet-native models work, what they cost to run, and where the risks hide.",["SaaS basics","Creator business","Platforms","Automation"],"photo-1519389950473-47ba0277781c","People working with laptops at a shared table"),
("business-technology","Business Technology","Software categories, tools and sensible adoption.","The right tool at the right stage saves time, the wrong one adds cost and complexity. Understand software categories, evaluation criteria and adoption habits before you buy.",["Software categories","CRM","Automation","Security basics"],"photo-1573164713988-8665fc963095","Developers working on screens"),
("innovation-trends","Innovation & Trends","AI, new models and changes shaping business.","Trends matter only when they change customer behaviour or your costs. These guides separate practical opportunity from noise, including honest limits of AI for small firms.",["AI in business","New models","Consumer shifts","Experimentation"],"photo-1475721027785-f74eccf877e2","Conference audience listening to a speaker"),
("franchising","Franchising","How franchises work, contracts and due diligence.","Franchising trades upfront fees and rules for a proven format and brand. Learn how the model works, what contracts contain and the due diligence to do with qualified legal advice in your jurisdiction.",["Franchise models","Contracts","Due diligence","Costs"],"photo-1486406146926-c627a92ad1ab","Commercial buildings viewed from below"),
("business-growth","Business Growth","Scaling, retention and expanding without breaking quality.","Growth exposes every weak system. These guides cover scaling, retention, hiring ahead of demand and expanding offers while protecting cash flow and quality.",["Scaling","Retention","Expansion","Partnerships"],"photo-1460925895917-afdab827c52f","Analytics charts on a laptop screen"),
("productivity-success","Productivity & Success","Focus, habits and sustainable founder performance.","Sustainable performance beats heroic burnout. Practical guidance on focus, prioritisation, delegation and routines that help founders and teams deliver consistently.",["Focus","Prioritisation","Habits","Time management"],"photo-1504868584819-f8e8b4b6d7e3","Person planning the week in a journal"),
("business-case-studies","Business Case Studies","Business model analysis and lessons, without invented numbers.","Case analysis is useful when it separates documented facts from interpretation. Our studies analyse model types and strategic choices, label analysis clearly, and never invent company figures or quotes.",["Model analysis","Strategy lessons","Market entry","Turnarounds"],"photo-1542744173-8e7e53415bb0","Team analysing charts in a meeting"),
]
CAT={c[0]:c for c in CATS}
ART_IMAGES=["photo-1507679799987-c73779587ccf","photo-1556742049-0cfed4f6a45d","photo-1460925895917-afdab827c52f","photo-1553877522-43269d4ea984","photo-1522071820081-009f0129c71c","photo-1559136555-9303baea8ebd","photo-1441986300917-64674bd600d8","photo-1497366216548-37526070297c","photo-1486312338219-ce68d2c6f44d","photo-1454165804606-c3d57bc86b40","photo-1553729459-efe14ef6055d","photo-1519389950473-47ba0277781c","photo-1552664730-d307ca884978","photo-1542744173-8e7e53415bb0","photo-1475721027785-f74eccf877e2","photo-1560179707-f14e90ef3623","photo-1486406146926-c627a92ad1ab","photo-1556761175-b413da4baf72","photo-1557804506-669a67965ba0","photo-1533750349088-cd871a92f312","photo-1521791136064-7986c2920216","photo-1499750310107-5fef28a66643","photo-1434030216411-0b793f4b4173","photo-1556740738-b6a63e27c4df","photo-1600880292203-757bb62b4baf","photo-1573164713988-8665fc963095","photo-1581291518857-4e27b48ff24e","photo-1504868584819-f8e8b4b6d7e3","photo-1556155092-490a1ba16284","photo-1586880244406-556ebe35f282","photo-1522202176988-66273c2fd55f","photo-1517245386807-bb43f82c33c4","photo-1554224155-6726b3ff858f","photo-1554224154-26032ffc0d07","photo-1563986768609-322da13575f3"]
GLOSSARY=[
("Break-even point","The sales level where total revenue equals total costs, so profit is zero.","A cafe with fixed costs of 4,000 a month and contribution of 4 per cup breaks even at 1,000 cups. Illustrative numbers only.",["Contribution margin","Fixed costs"],"how-to-calculate-profit"),
("Gross margin","Gross profit divided by revenue, shown as a percentage. It shows what remains after direct costs.","If revenue is 100 and direct costs are 60, gross margin is 40 percent.",["Gross profit","Markup"],"how-to-calculate-profit"),
("Cash flow","The movement of money into and out of a business over a period.","A profitable invoice paid 60 days late can still create a cash flow gap.",["Working capital","Runway"],"cash-flow-management"),
("Runway","How long current cash lasts at the current net burn rate.","Cash of 30,000 with net burn of 5,000 a month gives about 6 months of runway.",["Burn rate","Cash flow"],"cash-flow-management"),
("Product-market fit","Evidence that a defined market strongly wants your product and keeps using or buying it.","Repeat purchase and referrals without heavy discounts are common signals to investigate.",["Validation","Retention"],"product-market-fit"),
("Customer acquisition cost (CAC)","Total sales and marketing spend divided by new customers gained in the same period.","Spend of 2,000 that brings 40 customers gives a CAC of 50 per customer.",["Lifetime value","Conversion rate"],"customer-acquisition-strategy"),
("Lifetime value (LTV)","Estimated gross profit a customer generates over the relationship.","Monthly gross profit of 20 for 10 months gives an LTV of 200 before overheads.",["CAC","Retention","Churn"],"customer-retention-strategies"),
("Churn","The share of customers who stop buying or cancel in a period.","Losing 5 of 100 subscribers in a month is 5 percent monthly churn.",["Retention","LTV"],"customer-retention-strategies"),
("Bootstrapping","Building a business mainly from founder resources and revenue, without outside equity.","A service firm funding its first hire from client payments is bootstrapping.",["Venture capital","Equity"],"bootstrapping-vs-venture-capital"),
("Equity","Ownership in a company, usually shares.","Selling 10 percent equity means investors own one tenth of the company, subject to the agreement.",["Dilution","Valuation"],"startup-funding-options"),
("Business model","How a business creates, delivers and captures value, including who pays and why.","A subscription model charges recurring fees for ongoing access.",["Revenue model","Value proposition"],"business-model-explained"),
("Value proposition","The clear promise of benefit a customer gets, and why it beats alternatives.","Same-day local repair with a written guarantee is a value proposition.",["Positioning","Brand"],"how-to-build-a-brand"),
("Minimum viable product (MVP)","The smallest version of a product that tests the core value with real users.","A booking page with manual fulfilment can test demand before building full software.",["Validation","Prototype"],"how-to-validate-a-business-idea"),
("Working capital","Current assets minus current liabilities, the short-term money tied up in operations.","Stock and unpaid invoices increase working capital needs.",["Cash flow","Inventory"],"cash-flow-management"),
("Markup","The amount added to cost to set price, expressed as a percentage of cost.","Cost 50 with 60 percent markup gives a price of 80.",["Gross margin","Pricing"],"how-to-calculate-profit"),
("Conversion rate","The share of visitors or leads who take a desired action.","20 orders from 1,000 visits is a 2 percent conversion rate.",["Funnel","CAC"],"customer-acquisition-strategy"),
("Franchise fee","An upfront payment to a franchisor for the right to operate under its brand and system.","Fees, royalties and contract terms vary widely, so independent legal advice matters.",["Royalty","Territory"],"how-franchising-works"),
("SaaS","Software as a service: software accessed online, usually by subscription.","Accounting tools sold by monthly subscription are a common SaaS example.",["Subscription model","Churn"],"types-of-business-software"),
("Marketplace","A platform connecting buyers and sellers, usually earning commission or fees.","Trust, liquidity and dispute handling are core marketplace challenges.",["Commission","Network effects"],"lessons-from-global-business-models"),
("Net profit","Revenue minus all costs, including operating expenses, interest and tax where applicable.","Net profit is what remains after every cost of running the business.",["Gross profit","Operating profit"],"how-to-calculate-profit"),
]
LEGAL={
"about-us":("About Us","Business & Entrepreneurship is an independent educational publication for founders, owners and operators. We publish practical guides on starting, running and growing a business, written in plain language for a global audience with focus on the USA, UK, Canada and Australia. We are information only: we do not sell franchises, process investments, or provide personal financial, legal or tax advice. Where rules differ by country or state, we say so and point readers to qualified local professionals. Our identity is original, our numbers are either clearly labelled illustrative examples or omitted, and we never invent statistics, testimonials or results."),
"contact-us":("Contact Us","Honest contact status: a public contact email and postal address have not been published yet, so we will not invent one here. When the publisher confirms a monitored inbox, it will appear on this page. Until then, use the article feedback controls and the newsletter interest form on the homepage, which currently store responses only in your browser and do not send messages to us. Corrections are welcome in principle and will be handled under our Fact-Checking Policy once the contact channel is live."),
"editorial-policy":("Editorial Policy","We publish educational business guidance that is original, practical and honest about uncertainty. Articles are written and reviewed by our Editorial Team, dated, and updated when guidance changes. We do not fabricate statistics, quotes, company results, credentials or reviews. Illustrative numbers are labelled as illustrative. Finance, legal and tax content is general education, jurisdiction-qualified, and never personal advice. Advertising, when enabled, will be clearly labelled and kept separate from editorial content. We do not accept payment for positive coverage."),
"fact-checking-policy":("Fact-Checking Policy","Before publication we check claims against the article itself: any number must be an arithmetic result of stated inputs, a clearly labelled illustrative example, or removed. Named external facts require a real, citable source recorded by the editor, otherwise the claim is rewritten as general guidance or analysis. Case material distinguishes documented information from our analysis. Errors brought to our attention are corrected visibly with an updated date."),
"authors-contributors":("Authors & Contributors","Articles are published under the Business & Entrepreneurship Editorial Team byline. We do not invent author credentials, degrees or employment history. As named contributors join and their backgrounds can be verified, individual author pages will be added here with accurate biographies and article lists."),
"sources-references":("Sources & References","Our guides are primarily original educational explanations of established business concepts such as break-even analysis, cash flow and customer acquisition. When an article cites a specific external source, that source is named in the article itself. We do not list decorative references we have not used, and we do not cite statistics we cannot verify."),
"privacy-policy":("Privacy Policy","This static site currently stores preferences such as theme, bookmarks, checklist progress, feedback and newsletter interest only in your own browser local storage. We do not operate user accounts and we do not sell personal data. Analytics and advertising are not connected yet; if they are added, this policy will be updated before activation to name the providers, purposes and consent choices. Your browser controls can clear local storage at any time."),
"terms-of-use":("Terms of Use","Content on this site is general business education, not financial, legal, tax or investment advice. You are responsible for decisions you make and should obtain qualified advice for your jurisdiction and circumstances. Content may be read and shared with attribution and a link; wholesale republication requires permission. Tools and templates are provided as planning aids without warranty of outcome."),
"disclaimer":("Disclaimer","Business involves risk. Nothing here guarantees revenue, profit, funding, ranking or success. Calculator outputs depend entirely on the inputs you enter and the stated formulas. Franchise, investment, tax and legal decisions require qualified professional advice in your jurisdiction. Always verify current rules with official sources before acting."),
"cookie-policy":("Cookie Policy","This site uses browser local storage for theme, bookmarks, checklist progress and similar preferences. It does not currently set advertising cookies because advertising and analytics are not connected. If that changes, a consent notice and an updated cookie list will be published here before those tools are activated."),
}
def esc(s): return html.escape(str(s),quote=True)
def load_articles():
 arts=[]
 for f in sorted(glob.glob(os.path.join(ROOT,"data","articles-*.json"))):
  with open(f) as fh: arts+=json.load(fh)
 for i,a in enumerate(arts):
  a["image"]=img(a["image"]) if a.get("image") else img(ART_IMAGES[i%len(ART_IMAGES)])
  a["alt"]=a.get("alt") or f"Business illustration for {a['title']}"
  words=len((a["intro"]+" "+" ".join(p for s in a["sections"] for p in s["paras"])).split())
  a["words"]=words; a["reading"]=max(3,round(words/200)); a["date"]=a.get("date") or TODAY; a["updated"]=a.get("updated") or a["date"]
  a["url"]=f"/articles/{a['slug']}/"; a["categoryName"]=CAT[a["category"]][1]
 return arts
ARTS=load_articles()
BY_SLUG={a["slug"]:a for a in ARTS}
def canonical(path): return (BASE+path) if BASE else path
def write(path,content):
 full=os.path.join(ROOT,path.lstrip("/"))
 os.makedirs(os.path.dirname(full),exist_ok=True)
 with open(full,"w") as fh: fh.write(content)
def header():
 mega="".join(f'<a href="/business/{c[0]}/"><b>{esc(c[1])}</b><span>{esc(c[2])}</span></a>' for c in CATS)
 mobile="".join(f'<a href="/business/{c[0]}/">{esc(c[1])}</a>' for c in CATS)
 return f'''<a class="skip" href="#main">Skip to content</a><div class="progress" data-progress></div>
<header class="site"><div class="wrap nav">
<a class="logo" href="/" aria-label="{SITE} home"><span class="logo-mark" aria-hidden="true">B</span><span>Business &amp; Entrepreneurship<small>Build Smarter. Grow Better.</small></span></a>
<nav class="menu" aria-label="Main">
<a href="/">Home</a>
<span class="mega"><a href="/business/" aria-haspopup="true">Business</a><span class="mega-panel" role="menu">{mega}</span></span>
<a href="/business/startups/">Startups</a><a href="/business/entrepreneurship/">Entrepreneurship</a>
<a href="/business/business-strategy/">Strategy</a><a href="/business/marketing-sales/">Marketing</a>
<a href="/business/finance-accounting/">Finance</a><a href="/resources/">Resources</a>
<a href="/search/" aria-label="Search articles">Search</a>
<button class="iconbtn" data-theme-toggle aria-label="Switch theme">Theme</button>
</nav>
<button class="iconbtn burger" data-burger aria-expanded="false" aria-label="Open menu">Menu</button>
</div><div class="wrap mobile-menu" data-mobile-menu>
<a href="/">Home</a><a href="/articles/">All Articles</a><a href="/search/">Search</a><a href="/tools/">Calculators</a><a href="/glossary/">Glossary</a><a href="/resources/">Resources</a>
<details><summary>All 20 Categories</summary>{mobile}</details>
<button class="iconbtn" data-theme-toggle>Switch theme</button>
</div></header>'''
def footer():
 cats="".join(f'<a href="/business/{c[0]}/">{esc(c[1])}</a>' for c in CATS[:8])
 cats2="".join(f'<a href="/business/{c[0]}/">{esc(c[1])}</a>' for c in CATS[8:16])
 legal="".join(f'<a href="/{k}/">{v[0]}</a>' for k,v in LEGAL.items())
 return f'''<footer class="site"><div class="wrap"><div class="foot">
<div><a class="logo" href="/"><span class="logo-mark">B</span><span>Business &amp; Entrepreneurship</span></a>
<p class="muted">Practical, honest business education for founders and owners. Information only, not financial, legal or tax advice.</p>
<p class="muted">Social profiles: not published yet. We will link real profiles here when they exist, never invented ones.</p></div>
<div><h3>Categories</h3>{cats}</div><div><h3>More Categories</h3>{cats2}<a href="/business/">All 20 categories</a></div>
<div><h3>Company and Policies</h3>{legal}<a href="/studio/">Editorial Studio (local)</a><a href="/saved/">Saved Articles</a></div>
</div><p class="muted" style="margin-top:30px">Copyright 2026 Business &amp; Entrepreneurship. Educational content only. Images via Unsplash, credited on article pages.</p></div></footer>
<button class="btn to-top" data-to-top aria-label="Back to top">Top</button>
<script src="/assets/app.js" defer></script>'''
DEFAULT_OG=img("photo-1486406146926-c627a92ad1ab",1200)
def page(path,title,desc,body,schema=None,og_image=None,og_type="website",robots=None,published=None,updated=None):
 schema_html=""
 if schema: schema_html=f'<script type="application/ld+json">{json.dumps(schema)}</script>'
 og_image=og_image or DEFAULT_OG
 if len(desc)>165:
  cut=desc[:165]; dot=cut.rfind(". ")
  desc=cut[:dot+1] if dot>90 else cut.rsplit(" ",1)[0]
 return f'''<!DOCTYPE html><html lang="en" data-theme="dark"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{esc(canonical(path))}">
{('<meta name="robots" content="'+esc(robots)+'">') if robots else ''}
<meta property="og:type" content="{esc(og_type)}"><meta property="og:site_name" content="{esc(SITE)}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{esc(canonical(path))}">
<meta property="og:image" content="{esc(og_image)}">
{('<meta property="article:published_time" content="'+esc(published)+'">') if published else ''}{('<meta property="article:modified_time" content="'+esc(updated)+'">') if updated else ''}
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{esc(og_image)}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="manifest" href="/manifest.webmanifest">
<link rel="preconnect" href="https://images.unsplash.com"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&family=Playfair+Display:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css">{schema_html}</head>
<body>{header()}<main id="main">{body}</main>{footer()}</body></html>'''
def card(a,cls=""):
 return f'''<article class="card reveal {cls}"><a href="{a['url']}"><img loading="lazy" width="800" height="500" src="{a['image']}" alt="{esc(a['alt'])}"></a><div class="pad">
<a class="tag" href="/business/{a['category']}/">{esc(a['categoryName'])}</a>
<h3><a href="{a['url']}">{esc(a['title'])}</a></h3><p class="muted">{esc(a['excerpt'])}</p>
<div class="meta"><span>Editorial Team</span><span>{a['date']}</span><span>{a['reading']} min read</span></div></div></article>'''
def section(kicker,title,desc,inner,alt=False,link=None):
 return f'''<section class="block {'alt' if alt else ''}"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">{esc(kicker)}</span><h2>{esc(title)}</h2><p>{esc(desc)}</p></div>{('<a class="btn ghost" href="'+link[0]+'">'+esc(link[1])+'</a>') if link else ''}</div>{inner}</div></section>'''
def picks(slugs,n=3):
 out=[BY_SLUG[s] for s in slugs if s in BY_SLUG]
 return out[:n]

def homepage():
 featured=picks(["how-to-start-a-business","product-market-fit","cash-flow-management","how-to-build-a-brand"],4)
 latest=sorted(ARTS,key=lambda a:a["date"],reverse=True)[:12]
 latest_html='<div class="grid g3" id="latest-grid">'+"".join(card(a) if i<6 else card(a).replace('<article','<article hidden',1) for i,a in enumerate(latest))+'</div><p style="text-align:center;margin-top:24px"><button class="btn ghost" data-load-more="latest-grid">Load more articles</button></p>'
 cats_html='<div class="grid g4">'+"".join(
  f'<article class="card cat-card reveal"><img loading="lazy" src="{img(c[5],700)}" alt="{esc(c[6])}"><div class="pad"><h3><a href="/business/{c[0]}/">{esc(c[1])}</a></h3><p class="muted">{esc(c[2])}</p><div class="meta"><span>{sum(1 for a in ARTS if a["category"]==c[0])} article(s)</span><a href="/business/{c[0]}/">Explore</a></div></div></article>' for c in CATS)+'</div>'
 def trio(slugs): return '<div class="grid g3">'+"".join(card(a) for a in picks(slugs))+'</div>'
 gloss='<div class="grid g4">'+"".join(f'<article class="card"><div class="pad"><span class="tag">Glossary</span><h3>{esc(g[0])}</h3><p class="muted">{esc(g[1])}</p><a href="/glossary/">See definition and example</a></div></article>' for g in GLOSSARY[:4])+'</div>'
 hero_art=featured[0] if featured else ARTS[0]
 body=f'''
<section class="hero"><div class="wrap hero-grid"><div>
<span class="eyebrow">Premium Business Publication</span>
<h1>Build Smarter. Think Bigger. Grow Better.</h1>
<p class="lead">Practical guides, honest analysis and working tools for founders and owners: starting, marketing, finance, leadership and growth, explained without hype or invented numbers.</p>
<p><a class="btn" href="/business/">Explore Business Guides</a> <a class="btn ghost" href="/articles/">Latest Articles</a></p>
<form data-search-form role="search" style="margin-top:22px;max-width:520px"><label for="hero-search">Search {len(ARTS)} guides</label><input id="hero-search" type="search" placeholder="Try cash flow, validation, pricing"></form>
</div><figure class="hero-img" style="margin:0"><a href="{hero_art['url']}"><img fetchpriority="high" width="1200" height="675" src="{img('photo-1486406146926-c627a92ad1ab',1200)}" alt="Modern commercial buildings viewed from below"></a>
<figcaption style="padding:16px 20px"><span class="tag">Featured Story</span><h2 style="margin:6px 0"><a href="{hero_art['url']}">{esc(hero_art['title'])}</a></h2><p class="muted" style="margin:0">{esc(hero_art['excerpt'])}</p></figcaption></figure>
</div></section>
{section("Featured","Featured Business Stories","Editor-selected starting points across launch, fit, money and brand.",'<div class="featured">'+"".join(card(a) for a in featured[:3])+'</div>')}
{section("Categories","Explore All 20 Categories","Every hub has its own guides, subtopics and FAQs. Counts below are live from the published library.",cats_html,alt=True)}
{section("Latest","Latest Articles","The newest guides in the library, with author, date and reading time.",latest_html,link=("/articles/","All articles"))}
{section("Start","Start Your Business","Validation, planning and first customers, in the order founders actually need them.",trio(["how-to-validate-a-business-idea","how-to-write-a-business-plan","how-to-get-first-customers"]),alt=True)}
{section("Innovation","Startup & Innovation","Product-market fit, funding choices and how AI is changing small firms.",trio(["product-market-fit","bootstrapping-vs-venture-capital","ai-changing-small-business"]))}
{section("Growth","Marketing & Growth","Brand, acquisition and retention systems that compound.",trio(["how-to-build-a-brand","customer-acquisition-strategy","customer-retention-strategies"]),alt=True)}
{section("Owners","Small Business Insights","Ideas, expenses and operations for independent owners.",trio(["small-business-ideas","how-to-manage-business-expenses","small-business-vs-startup"]))}
{section("Strategy","Business Strategy & Leadership","Models, scaling decisions and leading a team well.",trio(["business-model-explained","how-to-scale-a-business","leadership-skills-for-founders"]),alt=True)}
{section("Analysis","Business Case Studies","Model analysis with documented facts separated from interpretation. No invented figures.",trio(["lessons-from-global-business-models","why-startups-fail","how-franchising-works"]),link=("/explorers/","Open Case Study Explorer"))}
{section("Editors","Editor's Picks","Guides our Editorial Team recommends first this season.",trio(["cash-flow-management","how-to-calculate-profit","sales-strategy-guide"]),alt=True)}
{section("Glossary","Business Glossary Preview","Plain definitions, examples and related terms for the language of business.",gloss,link=("/glossary/","Full glossary"))}
<section class="block"><div class="wrap"><div class="newsletter"><div>
<span class="eyebrow">Newsletter</span><h2 class="serif" style="font-size:38px;margin:10px 0">Smarter Business Insights, Delivered.</h2>
<p class="muted">One practical briefing for founders and owners. Honest status: the sending service is not connected yet, so joining today records interest in your browser only and sends nothing.</p></div>
<form data-newsletter novalidate><label for="nl-email">Email address</label><input id="nl-email" type="email" autocomplete="email" placeholder="you@example.com" required>
<p><button class="btn" type="submit">Register interest</button></p><p data-newsletter-msg role="status" class="muted"></p></form>
</div></div></section>'''
 schema={"@context":"https://schema.org","@graph":[
  {"@type":"Organization","name":SITE,"url":canonical("/"),"logo":canonical("/favicon.svg")},
  {"@type":"WebSite","name":SITE,"url":canonical("/"),"potentialAction":{"@type":"SearchAction","target":canonical("/search/")+"?q={query}","query-input":"required name=query"}}]}
 write("/index.html",page("/","Business & Entrepreneurship | Build Smarter, Grow Better","Practical business guides, category hubs, calculators and honest analysis for founders and owners. Starting, startups, marketing, finance, leadership and growth.",body,schema,img('photo-1486406146926-c627a92ad1ab',1200)))

def hub(c):
 slug,name,desc,intro,subs,pid,alt=c
 arts=[a for a in ARTS if a["category"]==slug]
 related=[x for x in CATS if x[0]!=slug][:4]
 feat=card(arts[0]) if arts else '<p class="muted">Guides for this hub are in preparation. Browse the full library meanwhile.</p>'
 latest='<div class="grid g3">'+"".join(card(a) for a in arts)+'</div>' if arts else ''
 faqs=[(f"What does the {name} hub cover?",intro),
       (f"Who is {name} guidance for?","Founders, owners and operators who want practical, honest education. Content is general information, not personal financial, legal or tax advice, and jurisdiction differences are flagged where they matter."),
       (f"How do I use the {name} guides?","Start with the featured guide, then follow subtopic links and related categories. Use the calculators and checklists in Resources to apply the ideas to your own numbers.")]
 body=f'''<div class="wrap"><nav class="bread" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/business/">Business</a> / {esc(name)}</nav>
<section class="hub-hero"><span class="eyebrow">Category Hub</span><h1>{esc(name)}</h1><p class="muted" style="font-size:19px;max-width:820px">{esc(intro)}</p>
<img fetchpriority="high" width="1400" height="788" src="{img(pid,1400)}" alt="{esc(alt)}"><p class="meta" style="margin-top:8px"><span>Image: Unsplash</span><span>{len(arts)} published guide(s) in this hub</span></p></section>
<section class="block" style="padding-top:10px"><div class="sec-head"><div><span class="eyebrow">Featured</span><h2>Start Here</h2></div></div><div class="grid g2">{feat}
<div class="card"><div class="pad"><span class="tag">Subtopics</span><h3>Explore Subtopics</h3><div class="chips">{"".join(f'<a class="chip" href="/search/?q={esc(s)}">{esc(s)}</a>' for s in subs)}</div>
<p class="muted">Subtopic links run a live search across the library, so results grow as we publish.</p>
<p><a class="btn ghost" href="/tools/">Open business calculators</a></p></div></div></div></section>
{section("Latest","Latest in "+name,"Every published guide in this category.",latest) if arts else ""}
<section class="block alt"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">Related</span><h2>Related Categories</h2></div></div>
<div class="grid g4">{"".join(f'<article class="card"><div class="pad"><h3><a href="/business/{r[0]}/">{esc(r[1])}</a></h3><p class="muted">{esc(r[2])}</p></div></article>' for r in related)}</div></div></section>
<section class="block"><div class="wrap"><h2 class="serif" style="font-size:36px">{esc(name)} FAQs</h2>
{"".join(f'<details class="faq"><summary>{esc(q)}</summary><p class="muted">{esc(a)}</p></details>' for q,a in faqs)}
<div class="adslot">Advertisement placeholder. AdSense is not connected yet, no ads are served here. This slot is configurable once the publisher provides an AdSense ID.</div>
</div></section></div>'''
 schema={"@context":"https://schema.org","@graph":[
  {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":canonical("/")},{"@type":"ListItem","position":2,"name":"Business","item":canonical("/business/")},{"@type":"ListItem","position":3,"name":name,"item":canonical(f"/business/{slug}/")}]},
  {"@type":"CollectionPage","name":name,"description":desc,"url":canonical(f"/business/{slug}/")},
  {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}]}
 write(f"/business/{slug}/index.html",page(f"/business/{slug}/",f"{name} Guides | {SITE}" if len(name)+len(SITE)+9<=65 else f"{name} Guides",desc+" "+intro[:110],body,schema,img(pid,1200)))

def business_index():
 cats='<div class="grid g4">'+"".join(f'<article class="card cat-card"><img loading="lazy" src="{img(c[5],700)}" alt="{esc(c[6])}"><div class="pad"><h3><a href="/business/{c[0]}/">{esc(c[1])}</a></h3><p class="muted">{esc(c[2])}</p><div class="meta"><span>{sum(1 for a in ARTS if a["category"]==c[0])} article(s)</span></div></div></article>' for c in CATS)+'</div>'
 body=f'<div class="wrap"><nav class="bread"><a href="/">Home</a> / Business</nav><section class="hub-hero"><span class="eyebrow">All Categories</span><h1>Business Categories</h1><p class="muted" style="font-size:19px">Twenty hubs covering the full founder journey, from first idea to scaling and leadership.</p></section>{cats}</div>'
 schema={"@context":"https://schema.org","@graph":[{"@type":"CollectionPage","name":"All 20 Business Categories","url":canonical("/business/")},{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":canonical("/")},{"@type":"ListItem","position":2,"name":"Business","item":canonical("/business/")}]}]}
 write("/business/index.html",page("/business/","All 20 Business Categories | "+SITE,"Explore all 20 Business & Entrepreneurship category hubs, from starting a business to case studies.",body,schema))

def article_page(a,idx):
 cat=CAT[a["category"]]
 toc="".join(f'<li><a href="#s{i}">{esc(s["heading"])}</a></li>' for i,s in enumerate(a["sections"]))
 toc+='<li><a href="#faqs">Frequently Asked Questions</a></li>'+('<li><a href="#sources">Official Sources and Further Reading</a></li>' if a.get("sources") else '')+'<li><a href="#apply-it">Apply It With Our Tools</a></li>'
 sections=""
 for i,s in enumerate(a["sections"]):
  sections+=f'<h2 id="s{i}">{esc(s["heading"])}</h2>'+"".join(f"<p>{esc(p)}</p>" for p in s["paras"])
  if s.get("table"):
   t=s["table"]; sections+='<div style="overflow-x:auto"><table><thead><tr>'+"".join(f"<th>{esc(h)}</th>" for h in t["head"])+"</tr></thead><tbody>"+"".join("<tr>"+"".join(f"<td>{esc(c)}</td>" for c in r)+"</tr>" for r in t["rows"])+"</tbody></table></div>"
  if s.get("example"):
   sections+=f'<div class="callout"><strong>Worked example:</strong> {esc(s["example"])}</div>'
  if i==1:
   sections+='<div class="callout"><strong>Important note:</strong> This guide is general business education. Tax, legal and finance rules vary by country and state, so confirm decisions with qualified local professionals and official sources.</div>'
  if i==2:
   sections+='<div class="adslot">Advertisement placeholder. AdSense is not connected yet, no ads are served here.</div>'
 sources=a.get("sources") or []
 sources_html=('<h2 id="sources">Official Sources and Further Reading</h2><ul>'+"".join(f'<li><a href="{esc(x["url"])}" rel="noopener" target="_blank">{esc(x["label"])}</a></li>' for x in sources)+'</ul>') if sources else ''
 related=[x for x in ARTS if x["category"]==a["category"] and x["slug"]!=a["slug"]][:3]
 if len(related)<3: related+= [x for x in ARTS if x not in related and x["slug"]!=a["slug"]][:3-len(related)]
 prev_a=ARTS[idx-1] if idx>0 else None; next_a=ARTS[idx+1] if idx+1<len(ARTS) else None
 faqs="".join(f'<details class="faq"><summary>{esc(f["q"])}</summary><p class="muted">{esc(f["a"])}</p></details>' for f in a.get("faqs",[]))
 body=f'''<div class="wrap"><nav class="bread" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/business/{a['category']}/">{esc(a['categoryName'])}</a> / {esc(a['title'])}</nav>
<div class="article-layout"><aside class="toc"><details class="toc-dropdown"><summary>Table of Contents <span class="toc-arrow" aria-hidden="true">&#9662;</span></summary><nav aria-label="Table of contents"><ul>{toc}</ul></nav></details></aside>
<article><a class="tag" href="/business/{a['category']}/">{esc(a['categoryName'])}</a>
<h1 class="serif" style="font-size:clamp(34px,5vw,54px);margin:12px 0">{esc(a['title'])}</h1>
<p class="muted" style="font-size:19px">{esc(a['excerpt'])}</p>
<div class="meta"><span>By Editorial Team</span><span>Published {a['date']}</span><span>Updated {a['updated']}</span><span>{a['reading']} min read</span></div>
<p><button class="iconbtn" data-bookmark="{a['slug']}">Bookmark this article</button> <button class="iconbtn" data-copy-link>Copy link</button>
<a class="iconbtn" href="https://twitter.com/intent/tweet?text={esc(a['title'])}" rel="noopener" target="_blank">Share on X</a>
<a class="iconbtn" href="https://www.linkedin.com/sharing/share-offsite/?url=" rel="noopener" target="_blank">Share on LinkedIn</a></p>
<figure style="margin:24px 0"><img fetchpriority="high" width="1200" height="675" src="{a['image']}" alt="{esc(a['alt'])}" style="border-radius:18px;height:420px;width:100%;object-fit:cover">
<figcaption class="meta" style="margin-top:8px"><span>{esc(a['alt'])}. Image via Unsplash.</span></figcaption></figure>
<div class="callout"><strong>Key takeaways</strong><ul>{"".join(f"<li>{esc(t)}</li>" for t in a.get('takeaways',[]))}</ul></div>
<div class="prose"><p>{esc(a['intro'])}</p>{sections}
<h2 id="faqs">Frequently Asked Questions</h2>{faqs}
{sources_html}<h2 id="apply-it">Apply It With Our Tools</h2><p>Turn this guide into numbers with the free <a href="/tools/">business calculators</a>, check terms in the <a href="/glossary/">glossary</a>, or work through the <a href="/resources/">planning checklists</a>.</p>
</div>
<div class="callout"><strong>About the author:</strong> Editorial Team, Business &amp; Entrepreneurship. We publish original educational guidance and do not invent credentials. See our <a href="/editorial-policy/">Editorial Policy</a> and <a href="/authors-contributors/">Authors page</a>.</div>
<div data-feedback><strong>Was this guide useful?</strong> <button class="iconbtn">Yes</button> <button class="iconbtn">Needs work</button><p data-feedback-msg class="muted" role="status"></p></div>
<nav class="grid g2" style="margin:30px 0">{('<a class="card"><div class="pad"><span class="tag">Previous</span><h3>'+esc(prev_a['title'])+'</h3></div></a>').replace('<a class','<a href="'+prev_a['url']+'" class') if prev_a else '<span></span>'}
{('<a class="card"><div class="pad"><span class="tag">Next</span><h3>'+esc(next_a['title'])+'</h3></div></a>').replace('<a class','<a href="'+next_a['url']+'" class') if next_a else '<span></span>'}</nav>
</article></div>
{section("Related","Related Articles","Continue in this topic cluster.",'<div class="grid g3">'+"".join(card(x) for x in related)+'</div>')}
<section class="block"><div class="wrap"><div class="newsletter"><div><h2 class="serif" style="font-size:34px">Smarter Business Insights, Delivered.</h2><p class="muted">Newsletter sending is not connected yet. Register interest and it is stored only in your browser.</p></div>
<form data-newsletter novalidate><label>Email address<input type="email" required placeholder="you@example.com"></label><p><button class="btn">Register interest</button></p><p data-newsletter-msg class="muted" role="status"></p></form></div></div></section>
</div>'''
 seo_title=a.get("seoTitle") or (a["title"] if len(a["title"])+len(SITE)+3>65 else f"{a['title']} | {SITE}")
 seo_desc=a.get("metaDescription") or a["excerpt"][:155].rsplit(" ",1)[0]
 schema={"@context":"https://schema.org","@graph":[
  {"@type":"Article","headline":a["title"],"description":a["excerpt"],"image":a["image"],"datePublished":a["date"],"dateModified":a["updated"],
   "author":{"@type":"Organization","name":"Business & Entrepreneurship Editorial Team"},"publisher":{"@type":"Organization","name":SITE},"mainEntityOfPage":canonical(a["url"])},
  {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":f["q"],"acceptedAnswer":{"@type":"Answer","text":f["a"]}} for f in a.get("faqs",[])]},
  {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":canonical("/")},{"@type":"ListItem","position":2,"name":a["categoryName"],"item":canonical(f"/business/{a['category']}/")},{"@type":"ListItem","position":3,"name":a["title"],"item":canonical(a["url"])}]}]}
 write(a["url"]+"index.html",page(a["url"],seo_title,seo_desc,body,schema,a["image"],og_type="article",published=a["date"],updated=a["updated"]))

def simple_page(path,title,desc,inner,robots=None):
 body=f'<div class="wrap"><nav class="bread"><a href="/">Home</a> / {esc(title)}</nav><section class="hub-hero"><h1>{esc(title)}</h1><p class="muted" style="font-size:18px;max-width:860px">{esc(desc)}</p></section>{inner}</div>'
 schema={"@context":"https://schema.org","@graph":[{"@type":"CollectionPage" if path in ("/articles/","/glossary/","/tools/","/resources/","/explorers/") else "WebPage","name":title,"description":desc,"url":canonical(path)},{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":canonical("/")},{"@type":"ListItem","position":2,"name":title,"item":canonical(path)}]}]}
 write(path+"index.html",page(path,f"{title} | {SITE}" if len(title)+len(SITE)+3<=65 else title,desc,body,schema,robots=robots))

def articles_index():
 grid='<div class="grid g3" id="all-articles">'+"".join(card(a) if i<9 else card(a).replace('<article','<article hidden',1) for i,a in enumerate(ARTS))+'</div><p style="text-align:center;margin-top:24px"><button class="btn ghost" data-load-more="all-articles">Load more articles</button></p>'
 simple_page("/articles/","All Articles",f"Browse all {len(ARTS)} published Business & Entrepreneurship guides across 20 categories.",grid)

def search_page():
 chips='<div class="chips"><button class="chip active" data-search-cat="all">All categories</button>'+"".join(f'<button class="chip" data-search-cat="{c[0]}">{esc(c[1])}</button>' for c in CATS)+'</div>'
 inner=f'''<label for="q">Search titles, content, categories and tags</label>
<input id="q" type="search" data-search-input placeholder="Try cash flow, franchise, pricing" autocomplete="off">
<div data-search-suggest style="display:grid;gap:6px;margin:12px 0"></div>{chips}
<p data-search-count class="muted" role="status"></p>
<div class="grid g3" data-search-results></div>
<p style="text-align:center;margin-top:24px"><button class="btn ghost" data-search-more hidden>Show more results</button></p>'''
 simple_page("/search/","Search Articles","Advanced search across titles, article content, categories and tags, with live suggestions, highlighting and category filters.",inner,robots="noindex,follow")

def glossary_page():
 items=""
 for term,definition,example,related,slug in GLOSSARY:
  rel=", ".join(related)
  link=f'<p><a href="/articles/{slug}/">Read the related guide</a></p>' if slug in BY_SLUG else ""
  items+=f'<article class="card" data-filter-item><div class="pad"><span class="tag">Glossary</span><h3>{esc(term)}</h3><p>{esc(definition)}</p><p class="muted"><strong>Example:</strong> {esc(example)}</p><p class="meta"><span>Related: {esc(rel)}</span></p>{link}</div></article>'
 inner=f'<label for="gq">Search glossary terms</label><input id="gq" type="search" data-filter-input="glossary-grid" placeholder="Try margin, CAC, runway"><div class="grid g3" id="glossary-grid" style="margin-top:22px">{items}</div>'
 simple_page("/glossary/","Business Glossary",f"{len(GLOSSARY)} plain-language business terms with definitions, examples, related terms and linked guides.",inner)

TOOLS=[
("breakeven","Break-even Calculator","Units needed to cover fixed costs.","Fixed costs / (price - variable cost per unit).",[("fixed","Fixed costs per period"),("price","Price per unit"),("variable","Variable cost per unit")]),
("margin","Gross Margin Calculator","Gross profit and margin percentage.","(Revenue - cost of goods) / revenue.",[("revenue","Revenue"),("cogs","Cost of goods sold")]),
("runway","Startup Runway Calculator","Months of cash at current net burn.","Cash available / monthly net burn.",[("cash","Cash available"),("burn","Monthly net burn")]),
("pricing","Pricing Calculator","Price needed for a target gross margin.","Cost / (1 - target margin).",[("cost","Unit cost"),("margin","Target gross margin percent")]),
("roi","ROI Calculator","Return on investment percentage.","(Gain - cost) / cost.",[("gain","Total gain or return"),("cost","Total cost")]),
("caclvt","CAC vs LTV Calculator","Acquisition cost versus lifetime gross profit.","CAC = spend / customers. LTV = monthly revenue per customer x gross margin x months retained.",[("spend","Sales and marketing spend"),("customers","New customers"),("revenue","Monthly revenue per customer"),("margin","Gross margin percent"),("months","Average months retained")]),
]
def tools_page():
 cards=""
 for kind,title,desc,formula,fields in TOOLS:
  inputs="".join(f'<label>{esc(l)}<input name="{n}" type="number" step="any" min="0" required></label>' for n,l in fields)
  cards+=f'''<form class="tool" data-calc="{kind}"><span class="tag">Calculator</span><h3 class="serif" style="font-size:26px">{esc(title)}</h3>
<p class="muted">{esc(desc)}</p><p class="meta"><span>Formula: {esc(formula)}</span></p>{inputs}
<p><button class="btn" type="submit">Calculate</button></p><div class="result" data-result role="status">Enter your numbers. Results use only your inputs, no market data is invented.</div></form>'''
 inner=f'<div class="grid g2">{cards}</div><div class="callout">Educational planning tools only. Outputs depend on your inputs and assumptions, and are not financial advice.</div>'
 simple_page("/tools/","Business Calculators","Six working calculators: break-even, gross margin, startup runway, pricing, ROI and CAC vs LTV, each with formula and edge-case handling.",inner)

PLAN_CHECK=["Define the customer and problem in one sentence","Interview at least 5 target customers and record exact words","Test willingness to pay before building the full offer","List one-time, fixed and variable startup costs","Choose legal structure with qualified local advice","Register the business and tax accounts as required locally","Open separate business banking","Set pricing from costs and target margin, not guesswork","Build a simple cash flow forecast for 12 months","Create a basic brand: name, logo, colours, tone","Launch a website or storefront with clear contact details","Plan first-customer channels and a weekly outreach target","Set up invoicing, bookkeeping and expense tracking","Write delivery and refund policies in plain language","Review numbers weekly: sales, cash, CAC, retention"]
def resources_page():
 checks="".join(f'<label class="check"><input type="checkbox" value="c{i}"><span>{esc(c)}</span></label>' for i,c in enumerate(PLAN_CHECK))
 plan_text="Business Plan Checklist\n"+"".join(f"[ ] {c}\n" for c in PLAN_CHECK)
 csv_text="section,prompt,answer\n"+"\n".join(f'"{s}","{q}",""' for s,q in [("Customer","Who exactly pays, and for what outcome?"),("Problem","What painful problem do they have today?"),("Offer","What do you sell, at what price?"),("Costs","What are fixed and variable costs?"),("Channels","How do first customers find you?"),("Milestones","What must be true in 90 days?")])
 inner=f'''<div class="grid g2">
<div class="tool" data-checklist="business-plan"><span class="tag">Checklist</span><h3 class="serif" style="font-size:28px">Business Plan Checklist</h3>
<p data-check-progress class="muted" role="status"></p>{checks}
<p><button class="btn" data-download="business-plan-checklist.txt" data-download-src="plan-text">Download checklist</button>
<button class="btn ghost" data-copy-src="plan-text">Copy checklist</button></p>
<pre id="plan-text" hidden>{esc(plan_text)}</pre></div>
<div>
<form class="tool" data-validator><span class="tag">Interactive</span><h3 class="serif" style="font-size:28px">Startup Idea Validator</h3>
<label>Problem clarity<select><option value="0">Vague idea, no clear problem</option><option value="1">Problem described, not yet evidenced</option><option value="2">Customers describe the problem unprompted</option></select></label>
<label>Customer access<select><option value="0">No way to reach buyers</option><option value="1">Some channels identified</option><option value="2">Direct access to target customers now</option></select></label>
<label>Willingness to pay<select><option value="0">No payment evidence</option><option value="1">Positive words, no money yet</option><option value="2">Pre-orders, deposits or paid pilots</option></select></label>
<label>Delivery feasibility<select><option value="0">Cannot deliver yet</option><option value="1">Manual delivery possible</option><option value="2">Repeatable delivery process exists</option></select></label>
<label>Economics<select><option value="0">Costs unknown</option><option value="1">Rough margin estimate</option><option value="2">Price, costs and margin calculated</option></select></label>
<p><button class="btn">Score my idea</button></p><div class="result" data-validator-result role="status">Answer honestly. Evidence beats enthusiasm.</div></form>
<div class="tool" style="margin-top:20px"><span class="tag">Template</span><h3 class="serif" style="font-size:28px">One-Page Plan Template (CSV)</h3>
<p class="muted">Download a spreadsheet-ready template covering customer, problem, offer, costs, channels and milestones.</p>
<p><button class="btn" data-download="one-page-business-plan.csv" data-download-src="csv-text">Download CSV template</button></p>
<pre id="csv-text" hidden>{esc(csv_text)}</pre></div>
</div></div>'''
 simple_page("/resources/","Planning Resources & Templates","Working checklists, an idea validator and downloadable templates. Progress is stored only in your browser.",inner)

def explorers_page():
 stages=[("Idea","Define the customer, problem and offer in one sentence each. Kill vague ideas early.","/articles/how-to-validate-a-business-idea/"),
 ("Validation","Interview customers and test willingness to pay with prototypes, landing pages or paid pilots.","/articles/how-to-validate-a-business-idea/"),
 ("Business Plan","Turn evidence into costs, pricing, cash flow assumptions and 90-day milestones.","/articles/how-to-write-a-business-plan/"),
 ("Launch","Register correctly for your jurisdiction, set up banking and bookkeeping, and ship a focused first offer.","/articles/how-to-start-a-business/"),
 ("Customer Acquisition","Pick one or two channels, measure CAC honestly, and double down only on what converts.","/articles/customer-acquisition-strategy/"),
 ("Growth","Improve retention, pricing and delivery quality before chasing new segments.","/articles/customer-retention-strategies/"),
 ("Scaling","Systemise hiring, processes and cash management so growth does not break quality.","/articles/how-to-scale-a-business/")]
 journey='<div class="timeline">'+"".join(f'<button class="stage" data-stage="{esc(n)}" data-desc="{esc(d)}" data-link="{l}">{esc(n)}</button>' for n,d,l in stages)+'</div><div class="callout" data-stage-panel></div>'
 models=[("Subscription","Recurring fees for ongoing access. Watch churn, service cost and cash collected upfront versus earned.","/articles/business-model-explained/"),
 ("Marketplace","Connect buyers and sellers and earn commission. Liquidity and trust are the hard parts.","/articles/lessons-from-global-business-models/"),
 ("SaaS","Software by subscription. Retention and support costs decide whether growth is healthy.","/articles/types-of-business-software/"),
 ("E-Commerce","Sell products online. Traffic, conversion, fulfilment and returns drive economics.","/articles/how-to-start-an-ecommerce-business/"),
 ("Franchise","License a brand and system for fees and royalties. Contract diligence is essential.","/articles/how-franchising-works/"),
 ("Service","Sell expertise or labour. Pricing, utilisation and hiring quality decide margins.","/articles/small-business-ideas/"),
 ("Advertising","Free or low-cost audience funded by advertisers. Audience trust and measurement are the product.","/articles/digital-marketing-for-small-business/")]
 model_html='<div class="chips">'+"".join(f'<button class="chip" data-stage="{esc(n)}" data-desc="{esc(d)}" data-link="{l}">{esc(n)}</button>' for n,d,l in models)+'</div><div class="callout" data-stage-panel></div>'
 cases=[("Subscription retention analysis","Model: subscription. Strategy: retention. Analysis only, no company figures claimed.","/articles/customer-retention-strategies/"),
 ("Marketplace trust analysis","Model: marketplace. Topic: trust and liquidity. Analysis only, no invented results.","/articles/lessons-from-global-business-models/"),
 ("Franchise due diligence analysis","Model: franchise. Topic: contracts and territory. Analysis only, seek legal advice locally.","/articles/how-franchising-works/"),
 ("Bootstrapped service growth","Model: service. Strategy: revenue-funded hiring. Analysis only.","/articles/bootstrapping-vs-venture-capital/")]
 case_html='<label>Filter case analysis<input type="search" data-filter-input="case-grid" placeholder="Try franchise, subscription, service"></label><div class="grid g2" id="case-grid" style="margin-top:18px">'+"".join(f'<article class="card" data-filter-item><div class="pad"><span class="tag">Case Analysis</span><h3><a href="{l}">{esc(n)}</a></h3><p class="muted">{esc(d)}</p></div></article>' for n,d,l in cases)+'</div>'
 inner=f'''<section class="block" style="padding-top:0"><h2 class="serif" style="font-size:36px">Startup Journey Explorer</h2><div data-explorer>{journey}</div></section>
<section class="block alt"><div class="wrap" style="padding:0"><h2 class="serif" style="font-size:36px">Business Model Explorer</h2><div data-explorer>{model_html}</div></div></section>
<section class="block"><h2 class="serif" style="font-size:36px">Case Study Explorer</h2><p class="muted">Filters cover model, strategy and topic. Every entry is labelled analysis, with no invented company figures.</p>{case_html}</section>'''
 simple_page("/explorers/","Business Explorers","Interactive Startup Journey, Business Model and Case Study explorers linked to full guides.",inner)

def studio_page():
 inner=f'''<div data-studio data-published="{len(ARTS)}" data-categories="{len(CATS)}">
<div class="callout"><strong>Honest status:</strong> This Editorial Studio is local only. Drafts are stored in this browser, there is no server CMS, login, roles, scheduling, uploads or publishing backend yet. Those need database and auth credentials from the publisher, documented in the repository. Export JSON to move drafts.</div>
<p data-studio-counts class="muted" role="status"></p>
<div class="grid g2"><form class="tool" data-studio-form>
<label>Title<input name="title" required></label><label>Slug<input name="slug" required placeholder="my-article-slug"></label>
<label>Category<select name="category">{"".join(f'<option value="{c[0]}">{esc(c[1])}</option>' for c in CATS)}</select></label>
<label>Tags<input name="tags" placeholder="comma, separated"></label><label>Author<input name="author" value="Editorial Team"></label>
<label>Status<select name="status"><option>Draft</option><option>Ready for review</option><option>Local published (not live)</option></select></label>
<label>SEO title<input name="seoTitle"></label><label>Meta description<textarea name="meta" rows="2"></textarea></label>
<label>Body (plain text, line breaks preserved in preview)<textarea name="body" rows="8" required></textarea></label>
<p><button class="btn">Save local draft</button></p></form>
<div><div class="tool"><h3 class="serif" style="font-size:26px">Local Drafts</h3><div data-studio-list></div>
<p><button class="btn ghost" data-studio-export>Export drafts JSON</button></p></div>
<div class="tool" style="margin-top:20px"><h3 class="serif" style="font-size:26px">Preview</h3><div data-studio-preview><p class="muted">Choose Preview on a draft.</p></div></div></div></div></div>'''
 simple_page("/studio/","Editorial Studio (Local)","Local draft management with real counts only. Server CMS, auth and roles are not implemented pending publisher credentials.",inner,robots="noindex,nofollow")

def legal_pages():
 for slug,(title,text) in LEGAL.items():
  inner=f'<div class="prose" style="max-width:820px"><p>{esc(text)}</p><p>Questions about this page will be answerable once a monitored contact channel is published on the <a href="/contact-us/">Contact page</a>. We do not publish invented email addresses or postal addresses.</p></div>'
  simple_page(f"/{slug}/",title,f"{title} for Business & Entrepreneurship, stated honestly with no invented details.",inner)

def misc():
 simple_page("/saved/","Saved Articles","Your bookmarked articles, stored only in this browser.",'<div data-saved-list><p class="muted">Loading bookmarks.</p></div>',robots="noindex,nofollow")
 body='<div class="wrap" style="padding:80px 22px;text-align:center"><span class="eyebrow">404</span><h1 class="serif" style="font-size:56px">Page Not Found</h1><p class="muted">That page does not exist. Try search or browse the categories.</p><p><a class="btn" href="/search/">Search articles</a> <a class="btn ghost" href="/business/">All categories</a></p></div>'
 write("/404.html",page("/404.html","Page Not Found | "+SITE,"The requested page could not be found.",body,robots="noindex,follow"))
 write("/favicon.svg",'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#101722"/><rect x="4" y="4" width="56" height="56" rx="11" fill="none" stroke="#C6A15B" stroke-width="2"/><text x="32" y="43" font-family="Georgia,serif" font-size="34" fill="#C6A15B" text-anchor="middle">B</text></svg>')
 write("/manifest.webmanifest",json.dumps({"name":SITE,"short_name":"Business","start_url":"/","display":"standalone","background_color":"#101722","theme_color":"#101722","icons":[{"src":"/favicon.svg","sizes":"any","type":"image/svg+xml"}]},indent=2))
 latest=max(a["updated"] for a in ARTS)
 dated=[("/",latest),("/business/",latest),("/articles/",latest),("/glossary/",TODAY),("/tools/",TODAY),("/resources/",TODAY),("/explorers/",TODAY)]
 dated+=[(f"/business/{c[0]}/",max([a["updated"] for a in ARTS if a["category"]==c[0]]+["2026-12-31"])) for c in CATS]
 dated+=[(a["url"],a["updated"]) for a in ARTS]
 dated+=[(f"/{k}/",TODAY) for k in LEGAL]
 urls=[u for u,_ in dated]
 sitemap='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{esc(canonical(u))}</loc><lastmod>{d}</lastmod></url>\n" for u,d in dated)+"</urlset>\n"
 write("/sitemap.xml",sitemap)
 write("/robots.txt",f"User-agent: *\nAllow: /\nDisallow: /studio/\nDisallow: /saved/\nSitemap: {canonical('/sitemap.xml')}\n")
 index=[{"slug":a["slug"],"title":a["title"],"excerpt":a["excerpt"],"category":a["category"],"categoryName":a["categoryName"],"tags":a.get("tags",[]),"url":a["url"],"image":a["image"],"alt":a["alt"],"reading":a["reading"],"text":(a["intro"]+" "+" ".join(p for s in a["sections"] for p in s["paras"]))[:1500]} for a in ARTS]
 write("/data/search-index.json",json.dumps(index))
 return urls

def main():
 assert len(CATS)==20, len(CATS)
 homepage(); business_index()
 for c in CATS: hub(c)
 for i,a in enumerate(ARTS): article_page(a,i)
 articles_index(); search_page(); glossary_page(); tools_page(); resources_page(); explorers_page(); studio_page(); legal_pages()
 urls=misc()
 print(f"categories={len(CATS)} articles={len(ARTS)} legal={len(LEGAL)} glossary={len(GLOSSARY)} sitemap_urls={len(urls)} base={BASE or '(relative)'}")
if __name__=="__main__": main()
