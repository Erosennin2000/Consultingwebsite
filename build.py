"""Writes the seven HTML pages. Edit text here, then run: python3 build.py"""
from pathlib import Path
from articles import ARTICLES
ROOT = Path(__file__).parent
BRAND = "Sennincorp"
NAV = [("advisory","Advisory"),("outsourcing","Outsourcing"),("industries","Industries"),("insights","Insights"),("about","About"),("careers","Careers")]

def page(slug, title, desc, body):
    here = ' aria-current="page"'
    links = "".join(f'<li><a href="{s}.html"{here if s==slug else ""}>{n}</a></li>' for s,n in NAV)
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | {BRAND}</title><meta name="description" content="{desc}">
<link rel="icon" href="assets/favicon.svg"><link rel="stylesheet" href="assets/style.css">
<script>document.documentElement.className="js"</script>
<script src="assets/main.js" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header><div class="wrap">
<a class="logo" href="index.html"><img src="assets/favicon.svg" alt="" width="30" height="30">{BRAND}</a>
<button class="btn menu" aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav" aria-label="Main"><ul>{links}<li><a class="btn" href="contact.html">Start a conversation</a></li></ul></nav>
</div></header>
<main id="main">{body}</main>
<footer><div class="wrap">
<a href="insights.html">Insights</a><a href="advisory.html">Advisory</a><a href="outsourcing.html">Outsourcing</a><a href="about.html">About</a><a href="careers.html">Careers</a><a href="contact.html">Contact</a>
<p>Content on this site is general information. It is not investment, legal or tax advice, or an offer or solicitation to invest. Employers named in founder biographies are part of individual career histories; they are not clients, partners or endorsers of {BRAND}.</p>
<p>&copy; 2026 {BRAND}</p>
</div></footer>
</body></html>
'''
    (ROOT/f"{slug}.html").write_text(html)

def head(h, p): return f'<div class="dark page-head"><div class="wrap"><h1>{h}</h1><p>{p}</p></div></div>'
def close(h, p, label, href): return f'<section class="close"><div class="wrap reveal"><h2>{h}</h2><p>{p}</p><a class="btn accent big" href="{href}">{label}</a></div></section>'
def rows(items): return '<div class="rows">'+"".join(f'<div class="row reveal"><h3>{a}</h3><p>{b}</p></div>' for a,b in items)+'</div>'
def cards(items): return '<div class="grid">'+"".join(f'<div class="card reveal"><h3>{a}</h3><p>{b}</p></div>' for a,b in items)+'</div>'

ADVISORY = [
("Strategy development","Where to play, how to win, and the plan that gets you there."),
("Business and venture building","Take a new product or venture from idea to a working business."),
("Transformation","Operating model, post-merger integration and performance improvement."),
("Technology and fintech","Technology choices, product operations and delivery of complex programmes."),
("Investment and venture capital","Investment readiness, due diligence, valuation and portfolio value creation."),
("Treasury","Liquidity, funding, fixed income and FX risk.")]
OUTSOURCING = [
("Customer support","Teams that answer your customers by phone, chat and email."),
("Back office and operations","Processing, data and day-to-day operational work."),
("Finance and accounting","Bookkeeping, reconciliations and reporting support."),
("Sales and lead generation","Prospecting, qualification and pipeline support."),
("Technology talent","Developers, analysts and product support.")]
STEPS = [("Scope","We agree the work, the volumes and what good looks like."),("Recruit","We find people who fit the role and your company."),("Train","They learn your product, tools and standards."),("Launch","The team starts, with close checks early on."),("Manage","We track quality and report back to you.")]
def steps(): return '<ol class="steps">'+"".join(f'<li class="reveal"><h3>{a}</h3><p>{b}</p></li>' for a,b in STEPS)+'</ol>'

# slug, name, role, summary, history
TEAM = [
("tobiloba","Tobiloba Fadesere","Chief Executive Officer","Works in impact investing and climate finance, with earlier experience in management consulting and corporate strategy.",
 ["Shell Foundation: Investment Manager, West Africa","UKNIAF: Infrastructure Finance Adviser","All On: Investment Associate","KPMG: Management Consultant","Coronation Merchant Bank: Strategy and Corporate Development","Stears: Columnist"]),
("damilola","Damilola Ojo","Chief Strategy Officer","Strategy and operations leader with experience across consulting, outsourcing and banking technology. Studied chemical engineering at the University of Lagos.",
 ["Hugo: Head, Business Operations and Strategy","McKinsey &amp; Company: Consultant","Coronation Merchant Bank: Head, IT Project Management Office"]),
("godfrey","Godfrey Omale","Chief Transformation Officer","Focuses on transformation, post-merger integration and value creation across energy, financial services and healthcare. PMP certified.",
 ["Seplat Energy: Manager, Post-Merger Integration","McKinsey &amp; Company: Consultant","Iwosan Investments: Senior Business Analyst, Investments and Value Creation","Ecobank: Business Analyst"]),
("joshua","Joshua Ishola","Chief Investment Officer","Investment and treasury executive covering portfolio management, infrastructure finance and capital markets. Studied banking and finance at Covenant University.",
 ["Canary Point: Head of Investment, Capital Markets and Treasury","Orbit 54: Investment Associate","Coronation Merchant Bank: Treasury, Fixed Income and Structured Products","Deloitte Nigeria: Financial Consultant"]),
("michael","Michael Ajileye","Chief Treasury Officer","Fixed income, global markets and treasury specialist with a grounding in corporate banking.",
 ["NOVA Bank: Chief Dealer","Coronation Merchant Bank: Fixed Income Trader, Global Markets and Treasury","Coronation Merchant Bank: Relationship Manager, Corporate Banking"])]
FIRMS = ["McKinsey &amp; Company","KPMG","Deloitte","Shell Foundation","Coronation Merchant Bank","Ecobank","Seplat Energy","NOVA Bank","Hugo","Canary Point","All On"]
def photo(s,n): return f'<div class="photo"><img src="assets/team/{s}.jpg" alt="{n}" width="112" height="112"></div>'


def mins(a): return max(1, round(sum(len(p.split()) for _,ps in a[5] for p in ps)/200))
def art(shape, cls=""): return f'<canvas class="art {cls}" data-shape="{shape}" aria-hidden="true"></canvas>'
def story(a, cls=""):
    slug,topic,title,dek,shape,_=a
    return f'<a class="story reveal {cls}" href="insight-{slug}.html" data-topic="{topic}">{art(shape)}<span class="tag">{topic} &middot; {mins(a)} min read</span><h3>{title}</h3><p>{dek}</p></a>'
faces = "".join(f'<a href="about.html#{s}">{photo(s,n)}{n}<small>{r}</small></a>' for s,n,r,_,_ in TEAM)
slides = "".join(f'<div class="slide{" on" if i==0 else ""}" data-shape="{a[4]}"><span class="tag">{a[1]}</span><h2>{a[2]}</h2><p>{a[3]}</p><a class="btn accent" href="insight-{a[0]}.html">Read the article</a></div>' for i,a in enumerate(ARTICLES[:4]))
tabs = "".join(f'<button type="button" aria-pressed="{"true" if i==0 else "false"}"><i></i>{a[1]}</button>' for i,a in enumerate(ARTICLES[:4]))
ticker = "".join(f"<span>{t}</span>" for t in ["Strategy","Transformation","Treasury","Investment","Fintech","Outsourcing","Venture building","Technology"])

page("index","Advisory, outsourcing and insights","Sennincorp: advisory, outsourcing and practical insights for SMEs, fintech and financial services.",
f'''<h1 class="sr">Sennincorp: expert advice and teams that deliver</h1>
<div class="dark feature" id="feature">{art(ARTICLES[0][4],"bg")}<div class="wrap"><div class="slides">{slides}</div>
<div class="tabs" role="group" aria-label="Featured articles">{tabs}<button type="button" id="hold">Pause</button></div></div></div>
<div class="ticker" aria-hidden="true"><div>{ticker*2}</div></div>
<section><div class="wrap"><div class="bar"><h2>Latest insights</h2><a href="insights.html">See all insights &rarr;</a></div>
<div class="mosaic">{story(ARTICLES[0],"lead")}{"".join(story(a) for a in ARTICLES[1:5])}</div></div></section>
<section class="dark"><div class="wrap"><h2>What can we help you with?</h2>
<form class="finder" action="contact.html"><span>I run a</span><select id="sector" aria-label="Your sector"><option>small or mid-sized business</option><option>fintech</option><option>financial institution</option><option>technology company</option></select><span>and I need help with</span><select id="need" aria-label="What you need"><option value="strategy-questions">setting strategy</option><option value="cash-view">managing cash</option><option value="outsource-first">getting more capacity</option><option value="fintech-launch">launching a product</option><option value="after-merger">transformation or a merger</option><option value="investor-ready">raising investment</option></select><button class="btn accent" type="submit">Show me where to start</button></form>
<div id="answer" aria-live="polite"></div></div></section>
<section><div class="wrap"><h2>How we work with you</h2><div class="doors">
<a class="card reveal" href="advisory.html"><h3>Advisory</h3><p>Strategy, venture building, transformation, investment and treasury.</p><span class="go">Explore advisory &rarr;</span></a>
<a class="card reveal" href="outsourcing.html"><h3>Outsourcing</h3><p>Managed teams for support, operations, finance, sales and technology.</p><span class="go">Explore outsourcing &rarr;</span></a></div></div></section>
<section style="background:#fff"><div class="wrap"><h2>Meet the partners</h2><p>Strategy, transformation, investment and treasury experience around one table.</p>
<div class="faces">{faces}</div><a class="btn" href="about.html">Read their backgrounds</a></div></section>
{close("Tell us what you're working on","A few lines is enough to start.","Start a conversation","contact.html")}''')

topics = ["All"] + [a[1] for a in ARTICLES]
page("insights","Insights","Practical articles on strategy, treasury, outsourcing, fintech, transformation and investment.",
head("Insights","Short, practical reading for people running and building businesses.")+
f'''<section><div class="wrap"><div class="tools"><div><label for="q">Search articles</label><input id="q" type="search"></div>
<div class="chips" role="group" aria-label="Filter by topic">{"".join(f'<button type="button" aria-pressed="{"true" if t=="All" else "false"}">{t}</button>' for t in topics)}</div></div>
<div class="mosaic list">{"".join(story(a) for a in ARTICLES)}</div>
<div id="none" hidden><h3>No articles match</h3><p>Try another word or topic.</p><button class="btn" type="button" id="clear">Clear filters</button></div></div></section>''')

for i,a in enumerate(ARTICLES):
    slug,topic,title,dek,shape,parts=a
    toc="".join(f'<li><a href="#s{j}">{h}</a></li>' for j,(h,_) in enumerate(parts))
    body="".join(f'<h2 id="s{j}">{h}</h2>'+"".join(f"<p>{x}</p>" for x in ps) for j,(h,ps) in enumerate(parts))
    more="".join(story(ARTICLES[(i+k)%len(ARTICLES)]) for k in (1,2,3))
    page(f"insight-{slug}",title,dek,
f'''<div id="read" aria-hidden="true"></div><div class="dark feature small">{art(shape,"bg")}<div class="wrap"><span class="tag">{topic} &middot; {mins(a)} min read</span><h1>{title}</h1><p>{dek}</p></div></div>
<section><div class="wrap article"><aside><b>In this article</b><ol>{toc}</ol><button class="btn" type="button" id="share">Copy link</button></aside>
<article><p class="draft">Draft for partner review. General information, not advice for your situation.</p><p class="by">By Sennincorp &middot; November 2026</p>{body}
<p><a class="btn" href="contact.html">Talk to us about this</a></p></article></div></section>
<section style="background:#fff"><div class="wrap"><h2>Keep reading</h2><div class="mosaic list">{more}</div></div></section>''')

page("advisory","Advisory","Strategy, venture building, transformation, investment and treasury advisory.",
head("Advisory","Senior expertise for the decisions that shape your business.")+
f'<section><div class="wrap"><h2>Where we help</h2>{rows(ADVISORY)}</div></section>'+
f'<section style="background:#fff"><div class="wrap"><h2>Ways to work with us</h2>{cards([("Project","A defined question, with agreed outputs and a timeline."),("Retainer","Ongoing access to advisers as decisions come up."),("Interim or fractional","An experienced leader in the seat, part time or for a set period.")])}</div></section>'+
close("Have a decision to make?","Tell us the question and when you need an answer.","Discuss a project","contact.html?topic=advisory"))

page("outsourcing","Outsourcing","Managed outsourcing teams for growing businesses.",
head("Outsourcing","Managed teams that take on the work, so you can focus on growth.")+
f'<section><div class="wrap"><h2>Teams we build</h2>{rows(OUTSOURCING)}</div></section>'+
f'<section class="dark"><div class="wrap"><h2>How it works</h2>{steps()}</div></section>'+
f'<section><div class="wrap"><h2>Ways to engage</h2>{cards([("Dedicated team","People who work only on your account."),("Shared service","Part of a team, suited to smaller or uneven volumes."),("Project team","Extra capacity for a defined piece of work.")])}</div></section>'+
close("Need extra hands?","Tell us the work and the volume.","Plan your team","contact.html?topic=outsourcing"))

page("industries","Industries","Sectors Sennincorp serves: SMEs, fintech, financial services and technology.",
head("Industries","The sectors we focus on.")+
f'<section><div class="wrap"><h2>Who we serve</h2>{rows([("Small and medium businesses","Clear plans, stronger operations and extra capacity without a large payroll."),("Fintech","Strategy, product operations, funding readiness and customer support."),("Financial services","Transformation, treasury, investment and technology programmes."),("Technology","Business building, go-to-market and teams that scale with you.")])}</div></section>'+
close("Don't see your sector?","Ask us. We'll say plainly whether we can help.","Ask about your sector","contact.html"))

people = "".join(f'''<article class="person reveal" id="{s}">{photo(s,n)}<div><h2>{n}</h2><p class="role">Co-founder, General Partner and {r}</p><p>{d}</p>
<details><summary>Career history</summary><ul>{"".join(f"<li>{x}</li>" for x in h)}</ul></details></div></article>''' for s,n,r,d,h in TEAM)
page("about","About","The founders and general partners of Sennincorp.",
head("About us","Sennincorp is led by five co-founders and general partners who bring strategy, transformation, investment and treasury experience.")+
f'<section><div class="wrap">{people}</div></section>'+
close("Work with the partners","Start with a conversation about what you need.","Start a conversation","contact.html"))

page("careers","Careers","Join Sennincorp as a consultant or join our talent pool.",
head("Careers","Two ways to join us.")+
'''<section><div class="wrap"><div class="doors">
<a class="card" href="contact.html?topic=consultant"><h3>Join as a consultant</h3><p>For experienced specialists in strategy, technology, finance, investment or treasury.</p><span class="go">Introduce yourself &rarr;</span></a>
<a class="card" href="contact.html?topic=talent"><h3>Join our talent pool</h3><p>For people who want to work in support, operations, finance, sales or technology teams.</p><span class="go">Register your interest &rarr;</span></a>
</div></div></section>''')

page("contact","Contact","Contact Sennincorp about advisory, outsourcing or careers.",
head("Start a conversation","Tell us what you need. This form prepares an email for you to send.")+
'''<section><div class="wrap">
<form id="enquiry">
<div><label for="topic">I'm interested in</label><select id="topic" name="topic"><option value="advisory">Advisory</option><option value="outsourcing">Outsourcing</option><option value="consultant">Joining as a consultant</option><option value="talent">Joining the talent pool</option></select></div>
<div><label for="name">Your name</label><input id="name" autocomplete="name" required></div>
<div><label for="email">Email address</label><input id="email" type="email" autocomplete="email" required></div>
<div><label for="company">Company (optional)</label><input id="company" autocomplete="organization"></div>
<div><label for="message">What do you need?</label><textarea id="message" required></textarea></div>
<div><button class="btn accent" type="submit">Prepare my email</button></div>
</form>
<div id="result" class="card" tabindex="-1"><h2>Your message is ready</h2><p id="status"></p><pre id="draft"></pre>
<div class="actions"><button class="btn" id="copy" type="button">Copy message</button><button class="btn" id="edit" type="button">Edit message</button></div></div>
</div></section>''')
