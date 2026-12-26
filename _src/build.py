#!/usr/bin/env python3
"""SK atelier static site generator. Run: python3 _src/build.py   (optional: BASE_URL=https://www.example.com.au)"""
import os, re, glob, html, json
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
BASE = os.environ.get("BASE_URL", "").rstrip("/")
EMAIL = "kudvesayali.sk@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/sayali-kudve-515366223"
YEAR = 2026

def sizes_of(name):
    return sorted(int(re.search(r'-(\d+)\.webp$', f).group(1)) for f in glob.glob(f"assets/img/{name}-*.webp"))

def pic(name, alt, sizes="100vw", loading="lazy", cls=""):
    ws = sizes_of(name)
    w = ws[-1]
    with Image.open(f"assets/img/{name}-{w}.webp") as im:
        h = round(im.size[1])
    srcset = ", ".join(f"assets/img/{name}-{x}.webp {x}w" for x in ws)
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="assets/img/{name}-{ws[min(1,len(ws)-1)]}.webp" srcset="{srcset}" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{html.escape(alt)}" loading="{loading}" decoding="async" data-full="assets/img/{name}-{w}.webp">')

HOUSES = [
 ("h-sandstone", "Sandstone two-storey family home", "Two-storey home with sandstone feature walls, timber garage door and glass balustrade balcony"),
 ("h-coastal", "Skillion-roof coastal home", "Two-storey skillion-roof home with timber-clad balcony and sandstone garage wall, ocean views beyond"),
 ("h-corner", "Corner-lot home, brick and black cladding", "Corner-lot two-storey home at dusk with brick base, black vertical cladding and low rendered fence walls"),
 ("h-curved", "Curved-roof hillside home", "Hillside home with curved roof over a timber-detailed balcony, stone feature columns and timber garage door"),
]
INTERIORS = [
 ("i-living-1","Living & dining","Living and dining space with a brass pendant feature over a stone-top table"),
 ("i-bed-1","Bedroom","Master bedroom with timber joinery wall and warm concealed lighting"),
 ("i-bath-1","Bathroom","Bathroom with striated stone-look tiles, glass screen and floating timber vanity shelf"),
 ("i-kitchen","Kitchen","Galley kitchen with handle-less cabinetry and under-cabinet lighting"),
 ("i-bed-3","Bedroom","Bedroom with quilted headboard wall and timber fluted panelling"),
 ("i-bath-2","Bathroom","Compact bathroom with black-framed glass screen and wall-hung toilet"),
 ("i-living-2","Living & dining","Open living and dining area with fluted TV feature wall and ring pendant"),
 ("i-bed-2","Bedroom","Bedroom with herringbone timber panelling and walk-in wardrobe wall"),
 ("i-bath-3","Bathroom","Bathroom with illuminated niche, trough basin and frosted window"),
 ("i-bed-4","Bedroom","Bedroom with timber wardrobe wall and patterned rug"),
 ("i-gym","Amenity space","Residents' gym with timber slat ceiling and linear lighting"),
 ("i-games","Amenity space","Residents' games lounge with pool table and feature brick wall"),
]

SERVICES = [
 ("Concept & sketch design","Site-responsive layouts and massing studies, so you can test ideas before committing to full documentation."),
 ("Working drawings","Floor plans, sections and elevations drafted in AutoCAD to your builder's or certifier's requirements."),
 ("Wall framing documentation","Framing layouts and details prepared for the build team, coordinated with plans and sections."),
 ("3D visualisation","SketchUp models and concept renders to explain a design to clients, councils and neighbours."),
 ("Kitchen, bath & laundry detailing","Joinery and wet-area internals drawn up so trades work from one clear set."),
 ("Interior concepts","Material palettes, lighting and joinery concepts that carry through from plan to finish."),
]
STEPS = [
 ("Send your brief","Share plans, a site survey or just a sketch. We reply with questions and a fixed-scope quote."),
 ("Agree scope & timeline","You approve a written scope, deliverables and turnaround before any drafting begins."),
 ("Design & draft","We work in rounds, with clear drawing sets and one consolidated list of changes per round."),
 ("Hand over","Final PDF and CAD files, organised for your builder, certifier or consultants."),
]
EXPERIENCE = [
 ("Studio 29","Australia","Residential documentation","Two residential lots: AutoCAD working drawings, floor plans and sections, wall framing documentation, kitchen, bath and laundry internals, and SketchUp 3D views."),
 ("HRC Building Group","Australia","Sloped-site residential","Single-storey home on a sloped bushland site, with documentation prepared alongside on-site construction progress."),
 ("SnG Consultants","India","Multi-storey & masterplanning","Mid- and high-rise residential, a heritage bungalow redevelopment, and phased township master planning, from plans and sections to electrical layouts."),
]
FAQ = [
 ("What do you need to give me a quote?","Anything you have: a sketch, a council or developer lot plan, an existing drawing set, or a link to a project folder. Tell us the state, the building type and when you need drawings. We'll confirm scope and price in writing."),
 ("Can you provide drawings for permit or building approval?","We prepare design and documentation drawings. Where your project needs sign-off by a registered architect, building designer or engineer, we'll tell you at the start, and we can coordinate with your chosen practitioner. SK atelier does not certify drawings."),
 ("Do you work with builders and project home companies?","Yes. We can work to your drawing standards, title blocks and layer conventions, and deliver PDF and CAD sets your team can use directly."),
 ("Are the images on this site built projects?","The house and interior images are concept visuals and design renders, labelled as such. Past project experience is credited to the firms we worked with, and the projects belong to them and their clients."),
 ("How do we work together?","Remotely, with clear rounds of feedback. We'll agree communication, file sharing and turnaround up front. Site visits can be arranged for projects where they are needed."),
]
STATES = ["NSW","VIC","QLD","SA","WA","TAS","ACT","NT"]

def head(title, desc, page, og="assets/og-logo.jpg", extra="", base=""):
    page = "" if page == "index.html" else page
    canon = f'<link rel="canonical" href="{BASE}/{page}">' if BASE else ""
    ogu = f'<meta property="og:url" content="{BASE}/{page}">' if BASE else ""
    ogi = f'{BASE}/{og}' if BASE else og
    return f'''<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{base}<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
{canon}
<meta name="theme-color" content="#3b1441">
<meta property="og:type" content="website"><meta property="og:site_name" content="SK atelier">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{ogi}">{ogu}
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/favicon.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=DM+Sans:wght@400;500;600&display=swap">
<link rel="stylesheet" href="style.css">
<noscript><style>.reveal{opacity:1;transform:none}</style></noscript>
{extra}
</head>
<body>
<a class="skip" href="{page if base else ""}#main">Skip to content</a>'''

def header(active):
    def a(href, label, key):
        cur = ' aria-current="page"' if key == active else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    return f'''
<header class="site-header" id="top">
 <div class="container bar">
  <a class="brand" href="index.html" aria-label="SK atelier, home">
   <img src="assets/logo-mark.webp" width="44" height="44" alt="" decoding="async">
   <span class="brand-text"><b>SK atelier</b><small>Design &amp; documentation</small></span>
  </a>
  <nav id="nav" class="nav" aria-label="Main">
   {a("index.html#services","Services","services")}
   {a("work.html","Work","work")}
   {a("index.html#process","Process","process")}
   {a("index.html#about","About","about")}
   {a("index.html#faq","FAQ","faq")}
   <a class="btn btn-sm nav-cta" href="index.html#enquiry" data-track="nav_quote">Request a quote</a>
  </nav>
  <button class="menu-btn" aria-expanded="false" aria-controls="nav" aria-label="Menu"><span></span><span></span></button>
 </div>
</header>'''

def footer():
    return f'''
<footer class="site-footer">
 <div class="container foot">
  <div>
   <div class="brand brand-foot"><img src="assets/logo-mark.webp" width="48" height="48" alt="" loading="lazy"><span class="brand-text"><b>SK atelier</b><small>Design &amp; documentation</small></span></div>
   <p class="foot-note">Design and drafting services for Australian builders, developers and homeowners. SK atelier does not certify drawings; where registered sign-off is required we will say so at the start of every project.</p>
  </div>
  <div>
   <h2 class="foot-h">Contact</h2>
   <ul class="plain">
    <li><a href="mailto:{EMAIL}" data-track="email_click">{EMAIL}</a></li>
    <li><a href="{LINKEDIN}" rel="noopener" target="_blank">LinkedIn</a></li>
    <li><a href="index.html#enquiry">Send an enquiry</a></li>
   </ul>
  </div>
  <div>
   <h2 class="foot-h">Studio</h2>
   <ul class="plain">
    <li><a href="index.html#services">Services</a></li>
    <li><a href="work.html">Work</a></li>
    <li><a href="privacy.html">Privacy</a></li>
   </ul>
  </div>
 </div>
 <div class="container legal">© {YEAR} SK atelier. Images are concept visuals unless stated.</div>
</footer>
<div class="lightbox" id="lightbox" hidden role="dialog" aria-modal="true" aria-label="Image viewer">
 <button class="lb-close" aria-label="Close">×</button><button class="lb-prev" aria-label="Previous">‹</button><button class="lb-next" aria-label="Next">›</button>
 <figure><img alt="" src="data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw=="><figcaption></figcaption></figure>
</div>
<a class="mobile-cta" href="index.html#enquiry" data-track="mobile_quote">Request a quote</a>
<script src="site-config.js"></script>
<script src="script.js" defer></script>
</body></html>'''

def jsonld():
    d = {"@context":"https://schema.org","@type":"ProfessionalService","name":"SK atelier",
         "description":"Design and documentation consultancy for Australian builders, developers and homeowners.",
         "areaServed":{"@type":"Country","name":"Australia"},"email":EMAIL,"sameAs":[LINKEDIN],
         "serviceType":["Residential design","Construction documentation","3D visualisation","Interior concepts"]}
    if BASE: d["url"] = BASE + "/"; d["logo"] = BASE + "/assets/logo-mark.webp"
    return f'<script type="application/ld+json">{json.dumps(d)}</script>'

def form():
    states = "".join(f'<option>{s}</option>' for s in STATES)
    return f'''
<section class="section enquiry" id="enquiry">
 <div class="container enq-grid">
  <div class="enq-copy reveal">
   <p class="eyebrow">Enquiry</p>
   <h2>Tell us about your project</h2>
   <p>Send what you have. We reply within one business day with questions and, where we can, a fixed-scope quote.</p>
   <ul class="ticks">
    <li>Fixed scope, written before work starts</li>
    <li>PDF and CAD files for your builder or certifier</li>
    <li>A copy of your enquiry lands in your inbox straight away</li>
   </ul>
   <p class="small">Prefer email? <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  </div>
  <form class="card form reveal" id="enquiry-form" novalidate>
   <div class="row">
    <label>Your name<input name="name" autocomplete="name" required></label>
    <label>Email<input name="email" type="email" autocomplete="email" required></label>
   </div>
   <div class="row">
    <label>Phone <span class="opt">(optional)</span><input name="phone" type="tel" autocomplete="tel"></label>
    <label>State<select name="state" required><option value="">Select</option>{states}<option>Other</option></select></label>
   </div>
   <fieldset><legend>I am a</legend>
    <label class="chip"><input type="radio" name="audience" value="Builder / developer" required><span>Builder or developer</span></label>
    <label class="chip"><input type="radio" name="audience" value="Homeowner"><span>Homeowner</span></label>
    <label class="chip"><input type="radio" name="audience" value="Other"><span>Other</span></label>
   </fieldset>
   <div class="row">
    <label>What do you need?<select name="service" required><option value="">Select</option>
     <option>Concept design</option><option>Working drawings</option><option>Wall framing documentation</option><option>3D visualisation</option><option>Kitchen / bath / laundry detailing</option><option>Interior concept</option><option>Not sure yet</option></select></label>
    <label>When do you need it?<select name="timeframe"><option value="">Select</option><option>As soon as possible</option><option>Within 2 to 4 weeks</option><option>1 to 3 months</option><option>Just exploring</option></select></label>
   </div>
   <label>About the project<textarea name="message" rows="4" required placeholder="Building type, number of storeys, site notes, what stage you are at"></textarea></label>
   <label>Link to plans or files <span class="opt">(optional)</span><input name="link" type="url" placeholder="Google Drive, Dropbox or similar"></label>
   <input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
   <label class="consent"><input type="checkbox" name="consent" required> I agree to SK atelier contacting me about this enquiry. <a href="privacy.html">Privacy</a></label>
   <button class="btn btn-lg" type="submit">Send enquiry</button>
   <p class="form-status" role="status" aria-live="polite"></p>
  </form>
 </div>
</section>'''

def index():
    house_cards = "".join(
        f'<figure class="work-card reveal"><button class="zoom" data-lb aria-label="View larger: {html.escape(t)}">{pic(n, alt, "(min-width:900px) 50vw, 100vw")}</button><figcaption><b>{t}</b><span>Concept visual</span></figcaption></figure>'
        for n,t,alt in HOUSES)
    int_strip = "".join(
        f'<figure class="strip-item reveal"><button class="zoom" data-lb aria-label="View larger: {html.escape(t)}">{pic(n, alt, "(min-width:900px) 25vw, 50vw")}</button><figcaption>{t}<span>Concept visual</span></figcaption></figure>'
        for n,t,alt in INTERIORS[:4])
    services = "".join(f'<article class="svc reveal"><span class="num">{i+1:02d}</span><h3>{t}</h3><p>{d}</p></article>' for i,(t,d) in enumerate(SERVICES))
    steps = "".join(f'<li class="reveal"><span class="num">{i+1}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for i,(t,d) in enumerate(STEPS))
    exp = "".join(f'<article class="exp reveal"><p class="eyebrow">{c}</p><h3>{n}</h3><p class="role">{r}</p><p>{d}</p></article>' for n,c,r,d in EXPERIENCE)
    faq = "".join(f'<details class="reveal"><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQ)
    faqld = json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]})
    return head("SK atelier | Design & documentation for Australian builders and homeowners",
                "SK atelier is a design and documentation consultancy for Australian builders, developers and homeowners. Concept design, working drawings, wall framing, 3D visualisation and interior concepts.",
                "index.html", extra=jsonld()+f'<script type="application/ld+json">{faqld}</script>') + header("") + f'''
<main id="main">
<section class="hero">
 <div class="container hero-grid">
  <div class="hero-copy">
   <p class="eyebrow">Design consultancy, Australia</p>
   <h1>Clear design and drawings, built around your site.</h1>
   <p class="lede">SK atelier takes homes from first concept to construction-ready documentation, for builders, developers and homeowners across Australia.</p>
   <div class="cta-row">
    <a class="btn btn-lg" href="#enquiry" data-track="hero_quote">Request a quote</a>
    <a class="btn btn-ghost btn-lg" href="work.html">See our work</a>
   </div>
   <ul class="hero-points"><li>Fixed-scope quotes</li><li>AutoCAD &amp; SketchUp</li><li>Reply within 1 business day</li></ul>
  </div>
  <figure class="hero-img">{pic("h-sandstone","Two-storey home with sandstone feature walls and timber garage door","(min-width:900px) 55vw, 100vw","eager")}<figcaption>Concept visual</figcaption></figure>
 </div>
</section>

<section class="paths">
 <div class="container path-grid">
  <article class="path reveal"><h2>For builders &amp; developers</h2><p>Reliable documentation support that fits your standards and your programme.</p>
   <ul class="ticks"><li>Working drawings and wall framing</li><li>Floor plans, sections, elevations</li><li>3D views for sales and approvals</li></ul>
   <a class="btn" href="#enquiry" data-audience="Builder / developer">Quote for my build</a></article>
  <article class="path reveal"><h2>For homeowners</h2><p>A calm, clear process from first idea to a drawing set your builder can price.</p>
   <ul class="ticks"><li>Concept layouts for your lot</li><li>Interior and joinery concepts</li><li>Drawings ready for your builder</li></ul>
   <a class="btn" href="#enquiry" data-audience="Homeowner">Discuss my home</a></article>
 </div>
</section>

<section class="section" id="services">
 <div class="container"><div class="head reveal"><p class="eyebrow">Services</p><h2>From first sketch to build-ready drawings</h2></div>
  <div class="svc-grid">{services}</div></div>
</section>

<section class="section alt" id="work">
 <div class="container"><div class="head reveal"><p class="eyebrow">Concept work</p><h2>Homes designed for Australian sites</h2><p class="sub">Concept visuals showing the range of looks we design: sandstone, timber, brick and curved roofs.</p></div>
  <div class="work-grid">{house_cards}</div>
  <div class="strip">{int_strip}</div>
  <p class="center"><a class="btn btn-ghost" href="work.html">View all concepts</a></p></div>
</section>

<section class="section" id="process">
 <div class="container"><div class="head reveal"><p class="eyebrow">Process</p><h2>Four steps, no surprises</h2></div>
  <ol class="steps">{steps}</ol></div>
</section>

<section class="section alt" id="about">
 <div class="container about-grid">
  <div class="reveal"><p class="eyebrow">About</p><h2>A small studio, led by Sayali Kudve</h2>
   <p>SK atelier brings four-plus years of residential and commercial design and documentation experience, across Australia and India, to every project. Sayali works in AutoCAD and SketchUp and focuses on drawings that builders can pick up and use without chasing clarifications.</p>
   <p>The experience below was gained as part of other firms' teams. The projects belong to those firms and their clients.</p></div>
  <div class="exp-grid">{exp}</div>
 </div>
</section>

<section class="section" id="faq">
 <div class="container narrow"><div class="head reveal"><p class="eyebrow">FAQ</p><h2>Good to know</h2></div>{faq}</div>
</section>
{form()}
</main>''' + footer()

def work():
    houses = "".join(
        f'<figure class="work-card reveal"><button class="zoom" data-lb aria-label="View larger: {html.escape(t)}">{pic(n, alt, "(min-width:900px) 50vw, 100vw")}</button><figcaption><b>{t}</b><span>Concept visual</span></figcaption></figure>'
        for n,t,alt in HOUSES)
    ints = "".join(
        f'<figure class="masonry-item reveal"><button class="zoom" data-lb aria-label="View larger: {html.escape(t)}">{pic(n, alt, "(min-width:1000px) 33vw, (min-width:600px) 50vw, 100vw")}</button><figcaption>{t}<span>Concept visual</span></figcaption></figure>'
        for n,t,alt in INTERIORS)
    return head("Work | SK atelier","Concept homes and interior design renders by SK atelier, a design and documentation consultancy for Australian builders and homeowners.","work.html","assets/og-logo.jpg") + header("work") + f'''
<main id="main">
<section class="page-hero"><div class="container"><p class="eyebrow">Work</p><h1>Concepts and visuals</h1>
 <p class="lede">These are concept visuals and design renders, not built projects. They show the way we design and present ideas.</p></div></section>
<section class="section tight"><div class="container"><h2 class="h3">Concept homes</h2><div class="work-grid">{houses}</div></div></section>
<section class="section alt tight"><div class="container"><h2 class="h3">Interior concepts</h2><div class="masonry">{ints}</div>
 <p class="center"><a class="btn btn-lg" href="index.html#enquiry" data-track="work_quote">Request a quote</a></p></div></section>
</main>''' + footer()

def privacy():
    return head("Privacy | SK atelier","How SK atelier handles enquiry information.","privacy.html") + header("") + f'''
<main id="main"><section class="page-hero"><div class="container narrow"><p class="eyebrow">Privacy</p><h1>Privacy notice</h1>
<p class="lede">Short version: we only use your details to reply to your enquiry.</p>
<h2 class="h3">What we collect</h2><p>The details you enter in the enquiry form: name, email, optional phone, state, project information and any link you choose to share.</p>
<h2 class="h3">How we use it</h2><p>To reply to you, prepare a quote and manage the project if you go ahead. A copy of each enquiry is stored in a private spreadsheet in SK atelier's Google account, and an acknowledgement email is sent to you automatically. We do not sell your information or use it for unrelated marketing.</p>
<h2 class="h3">Access and removal</h2><p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> to see, correct or delete your information.</p>
<h2 class="h3">Analytics</h2><p>This site does not set tracking cookies. If this changes, this page will be updated.</p>
</div></section></main>''' + footer()

def notfound():
    return head("Page not found | SK atelier","Page not found.","404.html", base='<base href="/">\n') + header("") + '''
<main id="main"><section class="page-hero"><div class="container"><p class="eyebrow">404</p><h1>That page isn't here</h1><p class="lede">Try the <a href="index.html">home page</a> or <a href="work.html">our work</a>.</p></div></section></main>''' + footer()

pages = {"index.html": index(), "work.html": work(), "privacy.html": privacy(), "404.html": notfound()}
for f, h in pages.items():
    open(f, "w", encoding="utf-8").write(h)
if BASE:
    urls = ["index.html","work.html","privacy.html"]
    open("sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{BASE}/{'' if u == 'index.html' else u}</loc></url>\n" for u in urls) + "</urlset>\n")
    open("robots.txt","w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
else:
    open("robots.txt","w").write("User-agent: *\nAllow: /\n")
print("built", list(pages))
