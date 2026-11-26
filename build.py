"""Writes the seven HTML pages. Edit text here, then run: python3 build.py"""
from pathlib import Path
ROOT = Path(__file__).parent
BRAND = "Sennincorp"
NAV = [("advisory","Advisory"),("outsourcing","Outsourcing"),("industries","Industries"),("about","About"),("careers","Careers")]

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
<a href="advisory.html">Advisory</a><a href="outsourcing.html">Outsourcing</a><a href="about.html">About</a><a href="careers.html">Careers</a><a href="contact.html">Contact</a>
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

marquee = "".join(f"<span>{f}</span>" for f in FIRMS) + "".join(f'<span aria-hidden="true">{f}</span>' for f in FIRMS)
faces = "".join(f'<a href="about.html#{s}">{photo(s,n)}{n}<small>{r}</small></a>' for s,n,r,_,_ in TEAM)

page("index","Advisory and outsourcing","Sennincorp pairs expert advisers with managed outsourcing teams for SMEs, fintech and financial services.",
f'''<div class="dark hero"><canvas id="strands" aria-hidden="true"></canvas><div class="wrap">
<h1>Expert advice. Teams that deliver.</h1>
<p>We help SMEs, fintechs and financial institutions set direction, build the business and run the work.</p>
<div class="actions"><a class="btn accent big" href="contact.html">Start a conversation</a><a class="btn ghost" href="about.html">Meet the partners</a></div>
</div></div>
<section><div class="wrap"><h2>What do you need?</h2>
<div class="doors">
<a class="card reveal" href="advisory.html"><h3>I need expertise</h3><p>Consultants in strategy, business building, transformation, investment and treasury.</p><span class="go">Explore advisory &rarr;</span></a>
<a class="card reveal" href="outsourcing.html"><h3>I need a team</h3><p>Outsourced people for support, operations, finance, sales and technology.</p><span class="go">Explore outsourcing &rarr;</span></a>
</div></div></section>
<section style="padding-top:0"><div class="wrap"><h2>Where our partners have worked</h2>
<div class="marquee"><div>{marquee}</div></div>
<p class="note">Individual career histories. These organisations are not Sennincorp clients or endorsers.</p></div></section>
<section style="background:#fff"><div class="wrap"><h2>Five partners, one firm</h2><p>Strategy, transformation, investment and treasury experience around one table.</p>
<div class="faces">{faces}</div><a class="btn" href="about.html">Read their backgrounds</a></div></section>
<section class="dark"><div class="wrap"><h2>How an outsourced team starts</h2>{steps()}</div></section>
{close("Tell us what you're working on","A few lines is enough to start.","Start a conversation","contact.html")}''')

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
