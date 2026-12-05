#!/usr/bin/env python3
"""Builds the Fab Rides static site into ../site/ (shared header/footer, 6 pages + one page per place).
Place content lives in tools/places.py.
site/assets/site.css is edited by hand; every HTML page is generated from this file."""
from pathlib import Path

from types import SimpleNamespace

import pages_it
import field_guides
import how_it_works
import fanurio
import trips_2027
from places import LINKS, PLACES
from places_it import LINKS_IT, PLACES_IT

OUT = Path(__file__).resolve().parent.parent / "site"
# Images live in site/assets/img (web copies made from Fabrizio's originals; sources stay off the repo).
LOGO = "assets/img/logo-bike-96.png"
HERO = "assets/img/hero-pale-1280.jpg"
HERO_SRCSET = "assets/img/hero-pale-800.jpg 800w, assets/img/hero-pale-1280.jpg 1280w, assets/img/hero-pale-1920.jpg 1920w"
# Social previews need a full address; it works once fab-rides.co.uk points to this site.
OG_IMAGE = "https://fab-rides.co.uk/assets/img/og-pale.jpg"
FFFN = "https://fabrizio.deliberali.com/fffn"
EMAIL = "fab@fab-rides.co.uk"

NAV = ["index.html", "ride.html", "climb.html", "ski.html", "where-we-gather.html", "2027.html", "join.html"]
# Pages that sit under a menu item (the item stays highlighted on them).
# Every trip-*.html page sits under the 2027 menu item.
NAV_PARENT = {"how-it-works.html": "join.html", "field-guides.html": "where-we-gather.html", "san-fanurio.html": "index.html"}

# English is the main version. Every page has an Italian twin with the same name plus "-it"
# (ride.html -> ride-it.html); the EN/IT button in the menu switches between the two.
T = {
    "en": {"html_lang": "en-GB", "skip": "Skip to content", "menu": "Menu", "menu_label": "Show menu",
           "nav": ["Home", "Ride", "Climb", "Ski", "Where We Gather", "2027", "Join Us"], "field_notes": "Field Notes",
           "switch_code": "IT", "switch_lang": "it", "switch_label": "Leggi questa pagina in italiano",
           "footer": "&copy; 2026 Fab Rides &middot; Winchester &amp; the Alps &middot; Run by Fab Campaigns Ltd, registered in England and Wales, company no. 10302961",
           "touch": "Get in touch", "fffn": "Fab&rsquo;s Friday Field Notes"},
    "it": {"html_lang": "it", "skip": "Vai al contenuto", "menu": "Menu", "menu_label": "Mostra il menu",
           "nav": ["Home", "Bici", "Arrampicata", "Sci", "Dove ci ritroviamo", "2027", "Unisciti a noi"], "field_notes": "Field Notes",
           "switch_code": "EN", "switch_lang": "en", "switch_label": "Read this page in English",
           "footer": "&copy; 2026 Fab Rides &middot; Winchester e le Alpi &middot; Gestito da Fab Campaigns Ltd, registrata in Inghilterra e Galles, numero 10302961",
           "touch": "Scrivici", "fffn": "Fab&rsquo;s Friday Field Notes"},
}


def it_slug(slug):
    return slug.replace(".html", "-it.html")


def other_slug(slug, lang):
    if lang == "it":
        return slug.replace("-it.html", ".html")
    return "index-it.html" if slug == "404.html" else it_slug(slug)


import hashlib

# Changes whenever site.css changes, so browsers never keep an old stylesheet.
CSS_VERSION = hashlib.sha256((OUT / "assets" / "site.css").read_bytes()).hexdigest()[:10]


def page(slug, title, desc, body, lang="en"):
    t = T[lang]
    cur = ' aria-current="page"'
    sfx = (lambda x: it_slug(x)) if lang == "it" else (lambda x: x)
    base = other_slug(slug, lang) if lang == "it" else slug
    here = "2027.html" if base.startswith("trip-") else NAV_PARENT.get(base, base)
    links = "\n".join(
        f'        <li><a href="{sfx(h)}"{cur if h == here else ""}>{label}</a></li>' for h, label in zip(NAV, t["nav"]))
    switch = (f'        <li><a class="lang" href="{other_slug(slug, lang)}" hreflang="{t["switch_lang"]}" '
              f'lang="{t["switch_lang"]}" aria-label="{t["switch_label"]}">{t["switch_code"]}</a></li>')
    home, join = sfx("index.html"), sfx("join.html")
    return f"""<!doctype html>
<html lang="{t["html_lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:site_name" content="Fab Rides">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="assets/img/favicon-32.png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/barlow-condensed-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/site.css?v={CSS_VERSION}">
</head>
<body>
<a class="skip" href="#content">{t["skip"]}</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{home}"><img src="{LOGO}" alt="" width="40" height="40"><span>Fab Rides</span></a>
    <input type="checkbox" id="nav-toggle" class="nav-toggle" aria-label="{t["menu_label"]}">
    <label for="nav-toggle" class="nav-btn">{t["menu"]}</label>
    <nav class="site-nav" aria-label="Main">
      <ul>
{links}
        <li><a class="ext" href="{FFFN}">{t["field_notes"]}</a></li>
{switch}
      </ul>
    </nav>
  </div>
</header>
<main id="content">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <span>{t["footer"]}</span>
    <span><a href="{join}">{t["touch"]}</a> &middot; <a href="{FFFN}">{t["fffn"]}</a></span>
  </div>
</footer>
</body>
</html>
"""


def head(title, sub):
    return f"""<div class="page-head"><div class="wrap"><h1>{title}</h1><p>{sub}</p></div></div>"""


def trip_head(back_href, back_label, title, sub):
    return (f'<div class="page-head"><div class="wrap"><p class="eyebrow"><a href="{back_href}">{back_label}</a></p>'
            f'<h1>{title}</h1><p>{sub}</p></div></div>')


def place_url(name, lang="en"):
    links = LINKS_IT if lang == "it" else LINKS
    return f"place-{links[name]}{'-it' if lang == 'it' else ''}.html"


def places(items, lang="en"):
    links = LINKS_IT if lang == "it" else LINKS
    more_word = "Scopri" if lang == "it" else "More about"
    cards = []
    for name, tag, text in items:
        if name in links:
            title = f'<h4><a href="{place_url(name, lang)}">{name}</a></h4>'
            short = "QECP" if name.startswith("Queen Elizabeth") else name.split(" / ")[0].split(",")[0]
            more = f'<a class="more" href="{place_url(name, lang)}">{more_word} {short} &rarr;</a>'
        else:
            title, more = f"<h4>{name}</h4>", ""
        cards.append(f'<div class="card place"><span class="tag">{tag}</span>{title}<p>{text}</p>{more}</div>')
    return f'<div class="grid">{"".join(cards)}</div>'


def table(headers, rows):
    th = "".join(f"<th scope=\"col\">{h}</th>" for h in headers)
    trs = "\n".join("<tr>" + "".join(f'<td data-label="{h}">{c}</td>' for h, c in zip(headers, r)) + "</tr>" for r in rows)
    return f'<div class="table-wrap"><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'


def section(inner):
    return f'<section><div class="wrap">{inner}</div></section>'


# ---------------- Winter pause (Nov 2026 to end of Jan 2027) ----------------
# Set WINTER_PAUSE = False in February 2027 to remove the notice and the table notes.
WINTER_PAUSE = True


def winter_notice(contact_href, lang="en"):
    if not WINTER_PAUSE:
        return ""
    if lang == "it":
        return section(f"""<div class="notice">
<p class="eyebrow">Fino alla fine di gennaio</p>
<h2>Stagione di ricostruzione</h2>
<p>Ogni anno di montagna ha i suoi mesi tranquilli, e questo inverno &egrave; il nostro. Fino alla fine di gennaio vengono prima gli impegni personali e di lavoro, e ci prendiamo il tempo per recuperare e ricostruire.</p>
<p>Per ora non c&rsquo;&egrave; un calendario fisso: le sessioni di arrampicata restano piccole, le uscite in bici sono meno, e i chilometri pi&ugrave; lenti. Qualche giornata ci sar&agrave; comunque, in piccoli gruppi e con poco preavviso. <a href="{contact_href}">Scrivici</a> per sapere cosa c&rsquo;&egrave; in programma.</p>
<p><strong>Il ritmo completo torna a febbraio.</strong></p>
</div>""")
    return section(f"""<div class="notice">
<p class="eyebrow">Until the end of January</p>
<h2>Rebuilding season</h2>
<p>Every mountain year has its quiet months, and this winter is ours. Until the end of January, personal and work commitments come first, and we&rsquo;re taking time to recover and rebuild.</p>
<p>For now there&rsquo;s no regular schedule: climbing sessions stay small, rides are fewer, and the miles are slower. Some days will still happen, in small groups and at short notice. <a href="{contact_href}">Message us</a> to hear what&rsquo;s planned.</p>
<p><strong>The full rhythm returns in February.</strong></p>
</div>""")


def rhythm_note(lang="en"):
    if not WINTER_PAUSE:
        return ""
    if lang == "it":
        return '<p class="note">In pausa quest&rsquo;inverno: il nostro ritmo regolare torna a febbraio.</p>'
    return '<p class="note">Paused this winter: our regular rhythm returns in February.</p>'


# ---------------- Home ----------------
home = f"""
<div class="hero">
  <img src="{HERO}" srcset="{HERO_SRCSET}" sizes="100vw" width="1920" height="1081" alt="Three riders descending a grassy ridge below the Pale di San Martino, Dolomites" fetchpriority="high">
  <div class="wrap">
<div class="hero-copy">
    <h1>We Ride. We Climb. We Explore.</h1>
    <p>A community of outdoor enthusiasts, from Hampshire trails to Dolomite ridgelines, forging authentic relationships through shared adventure.</p>
    <div class="btn-row"><a class="btn" href="join.html">Join the Community &rarr;</a></div>
  </div>
</div>
</div>
""" + winter_notice("join.html#contact") + section("""
<h2>Three Ways In</h2>
<div class="grid">
  <div class="card place"><span class="tag">Free</span><h3>Come along</h3><p>Friday rides, evenings at the wall, days at the crag. Close to home and open to all.</p><a class="more" href="join.html">Join us &rarr;</a></div>
  <div class="card place"><span class="tag">2027</span><h3>Travel with us</h3><p>Long weekends in the Alps and the UK, and a week on Karpathos. By invitation, costs shown before you commit.</p><a class="more" href="2027.html">The programme &rarr;</a></div>
  <div class="card place"><span class="tag">On your own</span><h3>Go your own way</h3><p>Our Field Guides: the routes, the people and the stories of each place, written down for you to use when it suits you.</p><a class="more" href="field-guides.html">Field Guides &rarr;</a></div>
</div>""") + section("""
<div class="prose">
<h2>What We Believe</h2>
<p>The most profound insights arrive in motion. Not in meeting rooms. Not on screens. Through the physical reality of shared effort: grinding up a climb together, belaying someone through their crux move, reading the mountain before the weather turns.</p>
<p>Fab Rides isn&rsquo;t a club, and it isn&rsquo;t about making money. There are no clients here, only fellow adventurers. What we trade is time, effort and stories. <em>Pochi ma buoni.</em> Few but good.</p>
<blockquote>Real adventure takes you out of your comfort zone with no idea of what the outcome will be.</blockquote>
<p><a href="san-fanurio.html">San Fanurio, the saint of things found, and why we keep him close &rarr;</a></p>
</div>""") + section("""
<h2>What We Do</h2>
<div class="grid">
  <div class="card"><h3>Ride</h3><p>Mountain biking across Hampshire, Surrey Hills, and the Dolomites. Social first, performance second.</p><a class="more" href="ride.html">Explore &rarr;</a></div>
  <div class="card"><h3>Climb</h3><p>Indoor walls and outdoor crags from Swanage to the Alps. All abilities, no ego.</p><a class="more" href="climb.html">Explore &rarr;</a></div>
  <div class="card"><h3>Ski</h3><p>Winter adventures in Valtellina and the wider Alps. Groomers, touring, fresh lines.</p><a class="more" href="ski.html">Explore &rarr;</a></div>
  <div class="card"><h3>Walk, Hike, Run</h3><p>Mountain days on foot with Fab as Mountain Leader in North Snowdonia, the Brecon Beacons, the Cairngorms and the Lake District. Summer walks in Valtellina, trail runs, and a week on the paths of North Karpathos.</p><a class="more" href="2027.html#walking">Explore &rarr;</a></div>
</div>""") + section("<h2>Our Rhythm</h2>" + rhythm_note() + table(["When", "What", "Who"], [
    ["<strong>Mon, Wed, Fri evenings</strong>", "Indoor climbing at Parthian Southampton", "All levels"],
    ["<strong>Friday mornings</strong>", "Local MTB loop", "Regulars, flexible schedules"],
    ["<strong>Saturdays</strong>", "Main community ride: Surrey Hills, QECP, destination days", "Open to all"],
    ["<strong>Sunday mornings</strong>", "Family-friendly rides, gentler pace, post-ride coffee", "Families, newer riders"],
    ["<strong>Seasonal trips</strong>", "Valtellina (Easter to October), Dolomites (May to July), ski touring (February, March and May in 2027), further afield", "By expression of interest"],
]) + """
<p data-gap>No booking systems. Just an invitation to join.</p>
<p>For now, Fab Rides runs under Fab Campaigns Ltd. We&rsquo;re deciding whether to keep it that way or give Fab Rides a structure of its own, and we&rsquo;ll share the decision here.</p>
<p><a href="how-it-works.html">How Fab Rides works: who leads and who pays &rarr;</a></p>
<div class="btn-row"><a class="btn ghost" href="where-we-gather.html">See Where We Gather &rarr;</a><a class="btn" href="join.html">Join the Community &rarr;</a></div>""") + section(f"""
<div class="prose">
<h2>Fab Riders</h2>
<p>Fab Riders is the name for all of us: friends new and old who share this ethos. The community has taken us from Hampshire trails to a stage race in South Africa, and on to multi-pitch routes in the Dolomites.</p>
<p>The adventures feed directly into the writing. Each Friday, experiences from our rides, crags, and mountains find their way into <strong>Fab&rsquo;s Friday Field Notes</strong>.</p>
<div class="btn-row"><a class="btn ghost" href="{FFFN}">Read Fab&rsquo;s Friday Field Notes &rarr;</a></div>
</div>""")

# ---------------- Ride ----------------
ride = head("Ride", "Social mountain biking. No egos. No drop rides. Just good trails and better company.") + section("""
<div class="prose">
<h2>How We Ride</h2>
<p>Every ride is social first, performance second. We wait at junctions. We regroup on climbs. We stop for photos, for chats, for the view. The goal isn&rsquo;t to smash a segment. It&rsquo;s to share an experience.</p>
<p>That doesn&rsquo;t mean we don&rsquo;t push ourselves. Some rides are technical. Some are long. Some involve proper climbing and descending that&rsquo;ll test your bike handling. But no one gets left behind, and no one feels like they&rsquo;re holding the group back.</p>
<p>Fab is a British Cycling Level 2 Mountain Bike Leader. Local rides stay free and informal. Longer days further from home are led by Fab and costed openly. <a href="how-it-works.html">How it works &rarr;</a></p>
<h3>What to Expect</h3>
<ul class="list">
<li><strong>Pace:</strong> Conversational. If we can&rsquo;t chat, we&rsquo;re going too hard.</li>
<li><strong>Duration:</strong> 2&ndash;4 hours. Always communicated in advance.</li>
<li><strong>Terrain:</strong> Mix of singletrack, bridleways, and occasional road links.</li>
<li><strong>Ability:</strong> All levels welcome. First time? Let us know.</li>
<li><strong>Post-ride:</strong> Pub stop or coffee. Half the relationship-building happens after the ride.</li>
</ul>
</div>""") + section("<h2>Where We Ride</h2>" + places([
    ("Queen Elizabeth Country Park", "Local anchor", "Our home trails. Flow tracks, pump track, proper enduro descents. 40 minutes from Winchester, the go-to for Friday mornings and Sunday rides."),
    ("Surrey Hills", "Destination day", "Technical singletrack, chalky climbs, best riding in the South East. Regular Saturday destination days. Carpools from Winchester."),
    ("Winchester", "Local &middot; Weekday", "Training loops from St Catherine&rsquo;s Hill or the Lainston House area. Quick Friday or Tuesday sessions."),
    ("Valtellina, Alps", "Community trips", "Our Alpine base. 50+ routes, proper mountain terrain. Community trips from Easter to October, by expression of interest."),
]) + '<p class="note" data-gap>We&rsquo;ve also raced Wines2Whales in South Africa and ridden the Dolomites. Fab Riders have a broad horizon.</p>') + section("""
<div class="prose">
<h2>On Hold: Cyclocross</h2>
<p>Cyclocross is something I want to explore with my daughters: mud, barriers, dismounts, laughter. It&rsquo;s on hold for now, because there isn&rsquo;t the time to do it properly. We&rsquo;ll come back to it.</p>
<h2 data-gap>What to Bring</h2>
<ul class="list">
<li>Mountain bike in good working order (hardtail or full suspension)</li>
<li>Helmet, mandatory</li>
<li>Water and snacks</li>
<li>Spare tube, pump, and basic tools</li>
<li>Layers appropriate for conditions</li>
</ul>
<p class="note">Need a bike service before joining? Ask us. We know a great mechanic.</p>
</div>""") + section("""
<div class="callout"><h3>Ready to ride?</h3><p>No booking system. No membership fee. Get in touch and come out for a session.</p><a class="btn" href="join.html">Join a Ride &rarr;</a></div>""")

# ---------------- Climb ----------------
climb = head("Climb", "Indoor walls and outdoor crags. Building strength, technique, and trust, one move at a time.") + section("""
<div class="prose">
<h2>Why We Climb</h2>
<p>Climbing strips everything down to essentials. You, the rock, and the problem in front of you. There&rsquo;s no hiding from your weaknesses. No shortcuts. Just honest feedback about where you are and what you need to work on.</p>
<p>It&rsquo;s also deeply social. Belaying requires trust. Beta-sharing builds connection. Celebrating sends creates community. We climb together because it makes us better, as climbers and as people.</p>
<h2 data-gap>The Journey</h2>
<p>This year I climbed 7a onsight indoors and came close to it outdoors. After a season of recovery, my goals for 2027 are 7a+ onsight, 7b redpoint, and E2 to E3 on outdoor trad, multi-pitch if I can. I&rsquo;m a qualified Mountain Leader, working towards the Rock Climbing Instructor award and logging days for my International Mountain Leader. Next year&rsquo;s trips to Bergen and Karpathos, and days in the Alps like this year&rsquo;s via ferratas and wild camps in the Schiara, are part of that log. I share this not as credentials but as context: I&rsquo;m on a journey too, and you&rsquo;re welcome to join wherever you are on yours.</p>
<p>Whether you&rsquo;re touching plastic for the first time or projecting your hardest grade, there&rsquo;s space here.</p>
</div>""") + section("""
<h2>Session Types</h2>
<div class="prose"><h3>Indoor Sessions</h3><p>Regular sessions at <a href="place-parthian-southampton.html">Parthian in Southampton</a> on Monday, Wednesday and Friday evenings. Building strength and technique all year, whatever the weather.</p>
<h3 data-gap>Outdoor Crags, UK</h3></div>""" + places([
    ("Portland", "Dorset coast", "World-class sport climbing on Dorset limestone. Sea cliffs, hard routes, extraordinary setting. Always worth the drive."),
    ("Swanage", "Dorset coast", "Coastal limestone with something for every grade. Beautiful setting. A community favourite for outdoor days."),
]) + """
<div class="prose" data-gap><h3>Alpine Climbing</h3><p>Multi-pitch routes in the Dolomites and Valtellina. Longer days, bigger exposure, deeper rewards. Occasional community trips for experienced climbers. The Dolomite limestone is unlike anything in the UK.</p></div>""") + section("""
<div class="prose">
<h2>What to Expect</h2>
<ul class="list">
<li><strong>Supportive atmosphere:</strong> No ego, no pressure. Try hard, fall off, try again.</li>
<li><strong>Mixed abilities:</strong> Everyone finds something to work on.</li>
<li><strong>Gear:</strong> Indoor, hire shoes at the wall if needed. Outdoor, let us know what you have.</li>
<li><strong>Beginners absolutely welcome:</strong> We get you climbing safely from session one.</li>
</ul></div>""") + section("""
<div class="callout"><h3>Come to a session</h3><p>First time climbing? Tell us. We&rsquo;ll make sure you leave wanting to come back.</p><a class="btn" href="join.html">Join a Session &rarr;</a></div>""")

# ---------------- Ski ----------------
ski = head("Ski", "Winter adventures in the Alps. From resort days to backcountry ski touring.") + section("""
<div class="prose">
<h2>Mountains in Winter</h2>
<p>There&rsquo;s nothing quite like the Alps in winter. The scale. The silence. The way a mountain transforms under snow. Whether you&rsquo;re carving groomers, exploring the backcountry on touring skis, or finding fresh lines off-piste, winter in the mountains is adventure in its purest form.</p>
<h2 data-gap>What We Offer</h2>
<h3>Resort Days</h3>
<p>Group days at resorts in Valtellina and the wider Alps. Skiing together, stopping for mountain lunches, sharing the experience. All abilities, from confident intermediates to expert skiers.</p>
<h3>Ski Touring</h3>
<p>For those wanting to go deeper: earn your turns through the backcountry. Skin up, ski down, find your own lines. Requires fitness, avalanche awareness, and appropriate gear. Smaller groups, bigger adventures.</p>
<h3>UK Sessions</h3>
<p>When Scotland delivers, we&rsquo;ll head north. Occasional dry slope sessions for off-season practice and pre-trip preparation.</p>
</div>""") + section("""
<h2>Our Valtellina Base</h2>
<p class="prose">Our Alpine base gives access to world-class skiing without the crowds. Bormio, Livigno and the Valle dei Forni, all within reach. Plus ski touring terrain that rivals anywhere in the Alps.</p>""" + places([
    ("Bormio", "Resort + Touring", "Long vertical drop, great piste variety, and serious off-piste when conditions are right. Our main resort base on winter trips."),
    ("Livigno", "Resort", "High altitude resort with reliable snow. Good for intermediate and advanced skiers. Accessible from Valtellina for a day trip."),
    ("Valle dei Forni", "Ski touring", "Above Santa Caterina, the Valle dei Forni opens onto some of the best ski touring routes in Europe. That&rsquo;s what brings us here."),
    ("Backcountry Touring", "Earn your turns", "Alpine touring terrain across the Valtellina valley. Requires touring setup and avalanche safety gear. Smaller groups, bigger rewards."),
]) + '<p data-gap>In 2027, our ski touring trips run in <strong>February</strong>, <strong>March</strong> and <strong>May</strong>. <a href="2027.html">See the programme &rarr;</a></p>') + section("""
<div class="prose">
<h2>What You Need</h2>
<ul class="list">
<li><strong>Resort skiing:</strong> Confident on red runs minimum. Own gear or hire locally.</li>
<li><strong>Ski touring:</strong> Good fitness, touring setup, avalanche safety gear (transceiver, probe, shovel). Some backcountry experience preferred.</li>
<li><strong>All trips:</strong> Travel insurance covering winter sports. Flexibility for weather windows.</li>
</ul></div>""") + section("""
<div class="callout"><h3>Interested in a winter trip?</h3><p>Get in touch to find out about the next Valtellina trip or ski touring day.</p><a class="btn" href="join.html">Get in Touch &rarr;</a></div>""")

# ---------------- Where We Gather ----------------
gather = head("Where We Gather", "Fab Rides doesn&rsquo;t have a headquarters. It has a geography: a loose, moving landscape of car parks, crags, trail heads, mountain huts, and the occasional exceptional pub.") + section("""
<div class="prose">
<h2>Winchester, Home Base</h2>
<p>Winchester is where most of us start. The city sits at the edge of good terrain: 40 minutes from Queen Elizabeth Country Park, an hour and a half from the Surrey Hills and from Portland. For rides, we meet at the QECP car park, or at the Battery in Oliver&rsquo;s Battery or Fab&rsquo;s Cave for local loops in West Wood. For climbing, it&rsquo;s Parthian in Southampton on Monday, Wednesday and Friday evenings.</p>
<p><a href="place-winchester.html">More about riding from Winchester &rarr;</a></p>
<p>After most sessions: either the pub nearest the trailhead, or coffee somewhere on the way back. The debrief is non-negotiable.</p>
<p>Want to go on your own? Each place below is getting its own <a href="field-guides.html">Field Guide</a>.</p>
</div>""") + section("<h2>South East England</h2>" + places([
    ("Queen Elizabeth Country Park", "MTB &middot; Hampshire", "Our local anchor. Flow trails, pump track, and enduro descents. The Friday morning default and regular Sunday venue. Car park meetup, confirmed per ride via Signal."),
    ("Surrey Hills", "MTB &middot; Surrey", "Saturday destination rides. Box Hill, Leith Hill, Holmbury: serious singletrack in beautiful woodland. Carpools arranged from Winchester. One of our most-visited spots."),
    ("Portland", "Climbing &middot; Dorset", "World-class sport climbing on Dorset limestone. Sea cliffs, hard routes, extraordinary setting. Day trips when conditions are good."),
    ("Swanage", "Climbing &middot; Dorset", "Coastal limestone with something for every grade. Beautiful setting, varied climbing. A community favourite for outdoor days."),
    ("Parthian Southampton", "Indoor &middot; Year-round", "Monday, Wednesday and Friday evenings. Graded walls for all abilities, and where most new climbers start with us before moving outside."),
])) + section("""<h2>The Alps, Valtellina Base</h2>
<p class="prose">The Alps aren&rsquo;t a destination we visit occasionally. They&rsquo;re part of how Fab Rides thinks and moves. We have a base in Valtellina, near Lake Como, and in the Dolomites, which anchors our seasonal community trips.</p>""" + places([
    ("Valtellina and Val di Mello", "MTB + Climbing", "Over 50 MTB routes in the valley and the peaks around it. Three kinds of rock: granite in Val di Mello, the purple-red Verrucano of Valgerola, and limestone at Lake Como. Trips from Easter to October."),
    ("Valgerola / Val Tartano / Spluga / Maloja", "Skiing", "World-class skiing without the overcrowded resorts. Community trips in February and March 2027. Ski touring terrain that rivals anywhere in the Alps."),
    ("Dolomites", "Climbing + MTB + Skiing", "Pale di San Martino. Tre Cime di Lavaredo. Iconic terrain for multi-day climbing and enduro riding. Where the adventures scale up."),
    ("Lake Como", "Climbing + Hiking", "Limestone climbing and multi-pitch around Lecco, the Sentiero del Viandante along the shore, and walks that end at good restaurants above Dervio, Bellano and Varenna."),
])) + section("""<h2>New Horizons</h2>
<p class="prose">We&rsquo;re always looking for the next place worth sharing.</p>""" + places([
    ("Bergen, Norway", "Exploring now", "We&rsquo;re exploring the mountains and fjords around Bergen, starting with a solo scouting trip in April 2027. <a href=\"trip-bergen-2027.html\">Know Bergen? Share a tip &rarr;</a>"),
    ("North Karpathos and Saria, Greece", "Next year", "Our first two trips are planned for next year: hiking, scrambling and living fully at the wild northern end of Karpathos and on Saria, the small island just across the channel. <a href=\"trip-karpathos-2027.html\">See the 2027 plans &rarr;</a>"),
])) + section("""
<div class="prose">
<h2>Beyond Europe</h2>
<p>Fab Riders go further when the right opportunity comes together. In 2025, a group of us raced <a href="place-wines2whales.html">Wines2Whales</a> in South Africa: three days of MTB through the Winelands. The organisers, the culture, the people were all exceptional. We&rsquo;re building the foundation to return stronger, this time with a bigger Winchester and Dolomites contingent.</p>
<p>International trips happen when the right group and the right event align. If you&rsquo;re interested in future adventures, <a href="join.html">get in touch</a>.</p>
</div>""") + section("""
<div class="prose">
<h2>After the Ride</h2>
<blockquote>Half the relationship-building happens after the ride. The trail is the opening; the rest is the conversation.</blockquote>
<p>The pub stop, the coffee, the glass of wine at the end of a long day in the mountains. These aren&rsquo;t afterthoughts. They&rsquo;re part of what makes Fab Rides what it is.</p>
<p>Curious about Fab Wines, the parallel community built around the same ethos, just with bottles rather than bikes? Visit <a href="https://fab-wines.co.uk">fab-wines.co.uk</a>.</p>
</div>""")

# ---------------- Join ----------------
join = head("Join the Community", "No membership form. No subscription. No performance standard. Just show up, ride your own ride, and see if this feels like your kind of people.") + winter_notice("#contact") + section("""
<div class="prose">
<h2>How It Works</h2>
<p>Fab Rides runs on a Signal group (<a href="https://fabrizio.deliberali.com/idea1">we don&rsquo;t use WhatsApp</a>), word of mouth, and the field notes that go out every Friday. When a session is happening, it&rsquo;s announced. You join if you can. Simple.</p>

<h3>The Weekly Rhythm</h3>
</div>""" + rhythm_note() + table(["Day", "Activity", "Where", "Who"], [
    ["<strong>Mon, Wed, Fri evenings</strong>", "Indoor climbing", "Parthian Southampton", "All levels"],
    ["<strong>Friday AM</strong>", "Local MTB loop", "QECP or Winchester", "Flexible schedules, regulars"],
    ["<strong>Saturday</strong>", "Main community ride or crag day", "Surrey Hills, Portland, or local", "Open to all"],
    ["<strong>Sunday AM</strong>", "Family-friendly ride or run", "QECP or Winchester local", "Families, newer riders"],
    ["<strong>Seasonal trips</strong>", "Alps, Dolomites, international adventures", "Valtellina, South Africa, beyond", "By expression of interest"],
]) + '<p class="note" data-gap>Sessions confirmed mid-week via <a href="https://signal.org">Signal</a>. Get in touch and we&rsquo;ll add you to the group.</p>') + section("""
<div class="prose">
<h2>Taking Part</h2>
<p>Mountain biking, climbing, scrambling and ski touring carry a risk of injury, and in the mountains, worse. Everyone who joins us takes part at their own risk and is responsible for their own safety, kit and decisions. Please be honest with us about your experience and fitness, so we can suggest the right day.</p>
<p>Fab Rides days are informal. We share skills and experience as friends; none of it is professional guiding or instruction unless we tell you so in writing. Children take part with a parent or guardian who stays responsible for them.</p>
<p>Make sure you&rsquo;re insured for what you plan to do, including mountain rescue when we&rsquo;re abroad.</p>
<h3>Costs, kept honest</h3>
<p>Fab Rides isn&rsquo;t here to make a profit. When a day or a trip has real costs, we share them fairly and openly: travel, accommodation, guides when we use them, and the training that keeps us safe. You&rsquo;ll know what something costs, and what that covers, before you commit. Covering those costs keeps Fab Rides going. Creating value for the people who come along is the reason we do it.</p>
<p><a href="how-it-works.html">Who leads and who pays, for every kind of day &rarr;</a></p>
</div>""") + section("""
<h2>Who Joins</h2>
<div class="grid">
  <div class="card"><h4>First-timers</h4><p>Never mountain biked or climbed outdoors? Tell us. We&rsquo;ll match you to the right session.</p></div>
  <div class="card"><h4>Families</h4><p>My daughters ride and climb with us. Sunday mornings are family-paced. The outdoors starts at home.</p></div>
  <div class="card"><h4>Adventure Seekers</h4><p>Ready to go bigger? Alpine trips, international races, multi-day touring. The community has a broad horizon.</p></div>
</div>""") + section("""
<div class="prose">
<h2>Your First Session</h2>
<ul class="list">
<li>Tell us it&rsquo;s your first time. We&rsquo;ll brief you before we set off.</li>
<li>No one gets dropped. We ride together, regroup, wait at junctions.</li>
<li>Bring appropriate kit. See the <a href="ride.html">Ride</a>, <a href="climb.html">Climb</a>, and <a href="ski.html">Ski</a> pages for specifics.</li>
<li>Plan to stay for coffee or a pub stop after.</li>
<li>Ask questions about routes, gear, technique. We like talking about this stuff.</li>
</ul></div>""") + section(f"""
<div class="callout" id="contact">
<h2>Get in Touch</h2>
<p>The simplest way to join is to message directly. No application process, no waitlist. Just a conversation about what you&rsquo;d like to do and when the next suitable session is.</p>
<p class="contact-line">Email <a href="mailto:{EMAIL}?subject=Joining%20Fab%20Rides"><code>{EMAIL}</code></a> with what you&rsquo;d like to do (ride, climb, ski) and we&rsquo;ll add you to the Signal group.</p>
<div class="btn-row"><a class="btn" href="mailto:{EMAIL}?subject=Joining%20Fab%20Rides">Email Fab Rides</a></div>
</div>
<div class="prose" data-gap>
<p>You&rsquo;ll also find Fabrizio&rsquo;s weekly reflections at <a href="{FFFN}"><strong>Fab&rsquo;s Friday Field Notes</strong></a>. The community often coalesces around the ideas and experiences shared there.</p>
<blockquote>The outdoors starts at home. Sometimes the most important adventure is the Sunday morning ride with your kids on a muddy Hampshire bridleway.<footer>Fabrizio, Fab Rides</footer></blockquote>
</div>""")

# ---------------- 2027 (English and Italian) ----------------
K27_SUBJECT = "Karpathos%202027"

karpathos27 = trip_head("2027.html", "2027", "North Karpathos", "Two trips of almost a week at the wild end of an island. By expression of interest and invitation only.") + section("""
<div class="prose">
<h2>2027 starts with an island</h2>
<p>We&rsquo;re planning two trips of almost a week each to the north of Karpathos, in the Dodecanese: one at the <strong>end of May</strong>, one <strong>somewhere between July and August</strong>.</p>
<p>There are no dates on this page yet, on purpose. Dates come after people. Right now it&rsquo;s a thought, and we&rsquo;re checking who wants to come and who is free.</p>
<p>Here&rsquo;s how it works. You tell us you&rsquo;re interested. We talk. Then each group comes together by invitation, so that everyone shares a similar ability, similar experience, the same values, and the same reason for going: to do something together. <em>Pochi ma buoni.</em></p>
</div>""") + section("""
<div class="prose">
<h2>Why North Karpathos</h2>
<p>The north of Karpathos is a different island. Steep mountains drop straight into the sea. Old cobbled mule paths link villages where tradition is still everyday life. There are very few roads, and some places you can only reach on foot or by boat. I walked these trails in 2026 and came home wanting to share them. It&rsquo;s a hiking paradise.</p>
<h2 data-gap>Our base: Diafani</h2>
<p>We stay in Diafani, the small harbour village on the north-east coast, at Hotel Nikos, a family-run hotel a couple of minutes&rsquo; walk from the port. I stayed there while scouting these routes. The plan is six nights.</p>
<ul class="list">
<li><strong>Your own room,</strong> single or double, en suite.</li>
<li><strong>Breakfast included.</strong></li>
<li><strong>Dinner is yours:</strong> a taverna on the harbour in Diafani, or up the hill in Olympos.</li>
<li><strong>Your days are yours too.</strong> Join the big days, go your own way, or do something more. I&rsquo;ll provide the support, the directions and the maps.</li>
</ul>
</div>""") + section("<h2>What We&rsquo;ll Do</h2><p class=\"prose\">Hiking and trail running on the paths of the north, at your own pace. These are the days we have in mind.</p>" + places([
    ("Olympos", "Hiking", "The mountain village on the ridge above Diafani, one of the most traditional in Greece. The old path links the two, and for those with legs left, it carries on to the summit of Profitis Ilias."),
    ("Ancient Vroukounda", "History + Hiking", "From the plateau of Avlona, a cobbled path drops to the ruins of the ancient city on the north-west tip: tombs cut into the rock, a cave chapel, the sea all around. No car gets there."),
    ("Tristomo", "Hiking", "A sheltered, almost deserted harbour at the northern tip, reached on the old path from Avlona through the hills."),
    ("The long walk of the north", "Big day", "A long day on foot around the northern end of Karpathos, joining up its paths. For those who want a proper day out."),
    ("Saria", "Boat + Hiking", "The uninhabited island across the narrow strait, a protected Natura 2000 site. The boat drops us off for a long hike across Saria, comes back to collect us, and lunch is organised before we cross home."),
    ("Nights out on Saria", "If the crew wants it", "At least one night of wild camping. If there are climbers with us, two nights, to explore the walls of the island and, with the right local permissions, start opening new routes. Without climbers, one night or none."),
]) + '<p class="note" data-gap>Camping kit: travel fast and light. A light tarp or a light tent and a sleeping mat is the best advice I can give.</p>') + section("""
<div class="prose">
<h2>Getting There</h2>
<ul class="list">
<li><strong>From London:</strong> we travel together on the same flights. Direct when the summer schedule allows it, otherwise via Athens with a short connection to Karpathos, which is probably the easier way.</li>
<li><strong>From elsewhere in Europe:</strong> we&rsquo;ll share the flight details with you. Athens is the natural meeting point: join us there and fly on to Karpathos together.</li>
<li><strong>The last stretch:</strong> the airport is at the southern end of the island and Diafani at the northern end, over an hour by road. We organise the transfer, by road or by boat, for everyone who lands with us.</li>
<li><strong>Arriving another way?</strong> Tell us. We&rsquo;ll book your room anyway and plan the days together.</li>
</ul>
<h2 data-gap>Good to Know</h2>
<ul class="list">
<li><strong>Water:</strong> there&rsquo;s little or none on the trails. You carry what you need between villages.</li>
<li><strong>Wind:</strong> the meltemi can stop the boats for a day, so the plan stays flexible.</li>
<li><strong>Heat:</strong> July and August are hot. Those days start early.</li>
<li><strong>Taking part:</strong> as always, at your own risk, with insurance that covers hiking, scrambling and climbing, mountain rescue included. Read <a href="join.html">Taking Part</a> before you write.</li>
<li><strong>Costs:</strong> shared fairly and openly, plus the trip&rsquo;s Field Guide. You&rsquo;ll know what it costs, and what that covers, before you commit. <a href="how-it-works.html">Who leads and who pays &rarr;</a></li>
</ul>
</div>""") + section("""
<div class="prose">
<h2>How the Group Comes Together</h2>
<p>I&rsquo;ll validate every group before we go, and that responsibility is mine. I&rsquo;ll check that we can get on together, physically and as people: similar fitness and experience on the hill, and the same values. Both matter. A week on a wild island is a lot more fun when the whole crew wants the same thing from it.</p>
</div>""") + section(f"""
<div class="callout" id="interest">
<h2>Express Your Interest</h2>
<p>Email <a href="mailto:{EMAIL}?subject={K27_SUBJECT}"><code>{EMAIL}</code></a> with &ldquo;Karpathos 2027&rdquo; in the subject, and tell us:</p>
<ul class="list">
<li>which window suits you: end of May, or July to August</li>
<li>what you&rsquo;d like to do: hike, trail run, wild camp, climb</li>
<li>your experience, and where you&rsquo;d fly from</li>
</ul>
<p>Expressing interest is the start of a conversation. Invitations follow once the groups take shape.</p>
<div class="btn-row"><a class="btn" href="mailto:{EMAIL}?subject={K27_SUBJECT}">Express Interest &rarr;</a></div>
</div>""")

karpathos27_it = trip_head("2027-it.html", "2027", "Karpathos del nord", "Due viaggi di quasi una settimana all&rsquo;estremit&agrave; selvaggia di un&rsquo;isola. Su manifestazione di interesse e solo su invito.") + section("""
<div class="prose">
<h2>Il 2027 comincia da un&rsquo;isola</h2>
<p>Stiamo pensando a due viaggi di quasi una settimana ciascuno nel nord di Karpathos, nel Dodecaneso: uno a <strong>fine maggio</strong>, uno <strong>tra luglio e agosto</strong>.</p>
<p>Qui non trovi ancora le date, ed &egrave; voluto. Prima vengono le persone, poi le date. Per ora &egrave; un&rsquo;idea, e stiamo verificando chi ha voglia di venire e chi &egrave; libero.</p>
<p>Funziona cos&igrave;. Ci dici che ti interessa. Ne parliamo. Poi ogni gruppo si forma su invito, perch&eacute; tutti abbiano un livello simile, un&rsquo;esperienza simile, gli stessi valori e lo stesso motivo per partire: fare qualcosa insieme. <em>Pochi ma buoni.</em></p>
</div>""") + section("""
<div class="prose">
<h2>Perch&eacute; il nord di Karpathos</h2>
<p>Il nord di Karpathos &egrave; un&rsquo;altra isola. Montagne ripide che cadono dritte nel mare. Vecchie mulattiere lastricate che uniscono paesi dove la tradizione &egrave; ancora vita di tutti i giorni. Pochissime strade, e posti che si raggiungono solo a piedi o in barca. Ho camminato su questi sentieri nel 2026 e sono tornato con la voglia di condividerli. &Egrave; un paradiso per chi cammina.</p>
<h2 data-gap>La base: Diafani</h2>
<p>Stiamo a Diafani, il piccolo porto sulla costa nord-est, all&rsquo;Hotel Nikos, un albergo a conduzione familiare a due minuti a piedi dal porto. Ci ho dormito mentre esploravo questi percorsi. L&rsquo;idea &egrave; di sei notti.</p>
<ul class="list">
<li><strong>Una camera tua,</strong> singola o doppia, con bagno.</li>
<li><strong>Colazione inclusa.</strong></li>
<li><strong>La cena &egrave; libera:</strong> una taverna sul porto di Diafani, oppure su a Olympos.</li>
<li><strong>Anche le giornate sono libere.</strong> Ti unisci alle uscite lunghe, vai per conto tuo, o fai qualcosa di pi&ugrave;. Io metto il supporto, le indicazioni e le mappe.</li>
</ul>
</div>""") + section("<h2>Cosa faremo</h2><p class=\"prose\">Escursionismo e trail running sui sentieri del nord, ognuno al suo ritmo. Queste sono le giornate che abbiamo in mente.</p>" + places([
    ("Olympos", "Escursionismo", "Il paese di montagna sul crinale sopra Diafani, tra i pi&ugrave; tradizionali della Grecia. Il vecchio sentiero unisce i due paesi e, per chi ha ancora gambe, prosegue fino alla cima del Profitis Ilias."),
    ("L&rsquo;antica Vroukounda", "Storia + Escursionismo", "Dall&rsquo;altopiano di Avlona una mulattiera lastricata scende alle rovine dell&rsquo;antica citt&agrave; sulla punta nord-ovest: tombe scavate nella roccia, una cappella in grotta, il mare tutto intorno. In auto non ci si arriva."),
    ("Tristomo", "Escursionismo", "Un approdo riparato e quasi disabitato sulla punta nord, che si raggiunge dal vecchio sentiero da Avlona attraverso le colline."),
    ("Il lungo giro del nord", "Giornata lunga", "Una lunga giornata a piedi intorno all&rsquo;estremit&agrave; nord di Karpathos, cucendo insieme i suoi sentieri. Per chi vuole una vera giornata fuori."),
    ("Saria", "Barca + Escursionismo", "L&rsquo;isola disabitata oltre lo stretto, area protetta Natura 2000. La barca ci lascia per una lunga traversata a piedi di Saria, torna a prenderci, e prima del rientro ci aspetta un pranzo organizzato."),
    ("Notti su Saria", "Se il gruppo lo vuole", "Almeno una notte in campeggio libero. Se con noi ci sono arrampicatori, due notti, per esplorare le pareti dell&rsquo;isola e, con i permessi locali giusti, cominciare ad aprire nuove vie. Senza arrampicatori, una notte o nessuna."),
]) + '<p class="note" data-gap>Attrezzatura per il bivacco: leggeri e veloci. Un telo tarp leggero o una tenda leggera e un materassino: &egrave; il consiglio migliore che posso darti.</p>') + section("""
<div class="prose">
<h2>Come arrivare</h2>
<ul class="list">
<li><strong>Da Londra:</strong> viaggiamo insieme sugli stessi voli. Diretti quando l&rsquo;orario estivo lo permette, altrimenti via Atene con una breve coincidenza per Karpathos, che probabilmente &egrave; la soluzione pi&ugrave; semplice.</li>
<li><strong>Dal resto d&rsquo;Europa:</strong> ti mandiamo i dettagli dei voli. Atene &egrave; il punto d&rsquo;incontro naturale: ci raggiungi l&igrave; e voliamo insieme a Karpathos.</li>
<li><strong>L&rsquo;ultimo tratto:</strong> l&rsquo;aeroporto &egrave; all&rsquo;estremit&agrave; sud dell&rsquo;isola e Diafani a quella nord, a pi&ugrave; di un&rsquo;ora di strada. Organizziamo noi il trasferimento, via terra o in barca, per chi atterra con noi.</li>
<li><strong>Arrivi in un altro modo?</strong> Dimmelo. Ti prenoto comunque la camera e organizziamo le giornate insieme.</li>
</ul>
<h2 data-gap>Buono a sapersi</h2>
<ul class="list">
<li><strong>Acqua:</strong> sui sentieri ce n&rsquo;&egrave; poca o niente. Porti con te quello che ti serve tra un paese e l&rsquo;altro.</li>
<li><strong>Vento:</strong> il meltemi pu&ograve; fermare le barche per un giorno, quindi il programma resta flessibile.</li>
<li><strong>Caldo:</strong> luglio e agosto sono caldi. Quei giorni si parte presto.</li>
<li><strong>Partecipazione:</strong> come sempre, a tuo rischio, con un&rsquo;assicurazione che copra escursionismo, scrambling e arrampicata, soccorso in montagna compreso. Leggi la sezione <a href="join-it.html">Partecipare</a> prima di scriverci.</li>
<li><strong>Costi:</strong> divisi in modo equo e trasparente, pi&ugrave; la Field Guide del viaggio. Saprai quanto costa, e cosa copre, prima di impegnarti. <a href="how-it-works-it.html">Chi guida e chi paga &rarr;</a></li>
</ul>
</div>""") + section("""
<div class="prose">
<h2>Come si forma il gruppo</h2>
<p>Ogni gruppo lo valido io prima di partire, e la responsabilit&agrave; &egrave; mia. Verifico che possiamo stare bene insieme, dal punto di vista fisico e umano: forma ed esperienza in montagna simili, e gli stessi valori. Contano entrambe le cose. Una settimana su un&rsquo;isola selvaggia &egrave; molto pi&ugrave; bella quando tutto il gruppo ne vuole la stessa cosa.</p>
</div>""") + section(f"""
<div class="callout" id="interest">
<h2>Manifesta il tuo interesse</h2>
<p>Scrivi a <a href="mailto:{EMAIL}?subject={K27_SUBJECT}"><code>{EMAIL}</code></a> con &ldquo;Karpathos 2027&rdquo; nell&rsquo;oggetto, e raccontaci:</p>
<ul class="list">
<li>quale periodo preferisci: fine maggio, oppure luglio-agosto</li>
<li>cosa ti piacerebbe fare: escursionismo, trail running, campeggio libero, arrampicata</li>
<li>la tua esperienza, e da dove partiresti</li>
</ul>
<p>Manifestare interesse &egrave; l&rsquo;inizio di una conversazione. Gli inviti arrivano quando i gruppi prendono forma.</p>
<div class="btn-row"><a class="btn" href="mailto:{EMAIL}?subject={K27_SUBJECT}">Manifesta interesse &rarr;</a></div>
</div>""")


BERGEN_SUBJECT = "Bergen%202027"
bergen27 = trip_head("2027.html", "2027", "Bergen", "A first solo look at the mountains and fjords around Bergen, around One Ocean Week.") + section("""
<div class="prose">
<h2>A first solo look</h2>
<p>In April I&rsquo;ll be in Bergen for <strong>One Ocean Week</strong> (17 to 23 April 2027), the city&rsquo;s week of conferences and events on a sustainable ocean. I&rsquo;ll stay for the conference, steal a few hours during the week, and add a few days before, after, or both to explore the mountains and fjords around the city.</p>
<p>This one is a solo scouting trip, like my first visit to Karpathos in 2026. The aim is to go back in 2028 with Fab Riders, a couple of times, the way we&rsquo;re doing with Karpathos next year.</p>
<h3>What I&rsquo;d like to find</h3>
<ul class="list">
<li><strong>Climbers</strong> to share a crag day with. The granite and gneiss around Bergen, from the coast at &Oslash;ygarden to the older multi-pitch at Telnes and Hagenes, is high on my list.</li>
<li><strong>Trail runners</strong> to run the mountains above the city with: Vidden, the plateau between Ulriken and Fl&oslash;yen, and whatever the locals run when nobody&rsquo;s watching.</li>
<li><strong>Cyclists</strong> who know the trails and gravel roads around Bergen.</li>
</ul>
<p>April in western Norway means rain and, on the high ground, possibly snow. The plan stays light and flexible.</p>
</div>""") + section(f"""
<div class="callout" id="bergen-tips">
<h2>Know Bergen?</h2>
<p>If you&rsquo;ve been, or you climb, run or ride there, I&rsquo;d love to hear from you: a crag, a trail, a person to meet, a caf&eacute; for after. Email <a href="mailto:{EMAIL}?subject={BERGEN_SUBJECT}"><code>{EMAIL}</code></a> with &ldquo;Bergen 2027&rdquo; in the subject.</p>
<div class="btn-row"><a class="btn" href="mailto:{EMAIL}?subject={BERGEN_SUBJECT}">Share a Tip &rarr;</a></div>
</div>""")

bergen27_it = trip_head("2027-it.html", "2027", "Bergen", "Un primo sguardo in solitaria sulle montagne e i fiordi intorno a Bergen, durante la One Ocean Week.") + section("""
<div class="prose">
<h2>Un primo sguardo in solitaria</h2>
<p>Ad aprile sar&ograve; a Bergen per la <strong>One Ocean Week</strong> (dal 17 al 23 aprile 2027), la settimana di conferenze ed eventi della citt&agrave; dedicata a un oceano sostenibile. Seguir&ograve; la conferenza, mi ritaglier&ograve; qualche ora durante la settimana e aggiunger&ograve; qualche giorno prima, dopo o entrambi, per esplorare le montagne e i fiordi intorno alla citt&agrave;.</p>
<p>Questo &egrave; un viaggio esplorativo in solitaria, come la mia prima volta a Karpathos nel 2026. L&rsquo;obiettivo &egrave; tornarci nel 2028 con i Fab Riders, un paio di volte, come faremo con Karpathos l&rsquo;anno prossimo.</p>
<h3>Cosa vorrei trovare</h3>
<ul class="list">
<li><strong>Arrampicatori</strong> con cui condividere una giornata in falesia. Il granito e lo gneiss intorno a Bergen, dalla costa di &Oslash;ygarden alle vie lunghe storiche di Telnes e Hagenes, sono in cima alla mia lista.</li>
<li><strong>Trail runner</strong> con cui correre sulle montagne sopra la citt&agrave;: Vidden, l&rsquo;altopiano tra Ulriken e Fl&oslash;yen, e quello che corrono i locali quando nessuno li guarda.</li>
<li><strong>Ciclisti</strong> che conoscono i sentieri e le strade bianche intorno a Bergen.</li>
</ul>
<p>Aprile nella Norvegia occidentale vuol dire pioggia e, in quota, forse neve. Il programma resta leggero e flessibile.</p>
</div>""") + section(f"""
<div class="callout" id="bergen-tips">
<h2>Conosci Bergen?</h2>
<p>Se ci sei stato, o ci arrampichi, corri o pedali, mi piacerebbe sentirti: una falesia, un sentiero, una persona da incontrare, un caff&egrave; per il dopo. Scrivi a <a href="mailto:{EMAIL}?subject={BERGEN_SUBJECT}"><code>{EMAIL}</code></a> con &ldquo;Bergen 2027&rdquo; nell&rsquo;oggetto.</p>
<div class="btn-row"><a class="btn" href="mailto:{EMAIL}?subject={BERGEN_SUBJECT}">Mandami un consiglio &rarr;</a></div>
</div>""")


# 2027 overview: the programme, month by month. Add a trip = a row here and its page in tools/trips_2027.py.
# (month EN, month IT, trip slug, name EN, name IT, what EN, what IT, kind EN, kind IT, who leads EN, who leads IT)
PROGRAMME_27 = [
    ("February", "Febbraio", "trip-valgerola-2027", "Valgerola", "Valgerola", "Ski touring", "Scialpinismo", "Group long weekend", "Weekend lungo di gruppo", "Peers, or a local guide when needed; always with five or more", "Da compagni, o una guida locale quando serve; sempre in cinque o pi&ugrave;"),
    ("March", "Marzo", "trip-skis-and-rock-2027", "Skis and Rock: Bergamasque Alps or Spluga, and Lecco", "Sci e roccia: Orobie bergamasche o Spluga, e Lecco", "Ski touring + climbing", "Scialpinismo + arrampicata", "Group long weekend", "Weekend lungo di gruppo", "Peers, or a local guide when needed; always with five or more", "Da compagni, o una guida locale quando serve; sempre in cinque o pi&ugrave;"),
    ("April", "Aprile", "trip-bergen-2027", "Bergen, Norway", "Bergen, Norvegia", "Mountains and fjords around One Ocean Week", "Montagne e fiordi durante la One Ocean Week", "Solo scouting", "Esplorativo in solitaria", "Fab, solo", "Fab, da solo"),
    ("May", "Maggio", "trip-forni-2027", "Valle dei Forni", "Valle dei Forni", "Ski touring + climbing", "Scialpinismo + arrampicata", "Group long weekend", "Weekend lungo di gruppo", "Peers, or a local guide when needed; always with five or more", "Da compagni, o una guida locale quando serve; sempre in cinque o pi&ugrave;"),
    ("End of May", "Fine maggio", "trip-karpathos-2027", "North Karpathos, Greece", "Karpathos del nord, Grecia", "Hiking, trail running, nights out", "Escursionismo, trail running, notti fuori", "Almost a week, by invitation", "Quasi una settimana, su invito", "Fab hosts; an International Mountain Leader if and when needed", "Fab organizza; un International Mountain Leader se e quando serve"),
    ("June", "Giugno", "trip-sicily-2027", "Sicily", "Sicilia", "Sport climbing", "Arrampicata sportiva", "Group long weekend", "Weekend lungo di gruppo", "Peers, or a local guide when needed; always with five or more", "Da compagni, o una guida locale quando serve; sempre in cinque o pi&ugrave;"),
    ("June, maybe September", "Giugno, forse settembre", "trip-snowdonia-2027", "Snowdonia: Craig yr Ysfa", "Snowdonia: Craig yr Ysfa", "Mountain trad", "Trad di montagna", "Group long weekend", "Weekend lungo di gruppo", "Fab, with one partner; an instructor for anyone else", "Fab, con un compagno; un istruttore per gli altri"),
    ("July", "Luglio", "trip-schiara-2027", "Schiara, Dolomiti Bellunesi", "Schiara, Dolomiti Bellunesi", "Via ferrata, nights out", "Vie ferrate, notti fuori", "Group long weekend", "Weekend lungo di gruppo", "Peers, or a local guide when needed; always with five or more", "Da compagni, o una guida locale quando serve; sempre in cinque o pi&ugrave;"),
    ("July to August", "Luglio-agosto", "trip-karpathos-2027", "North Karpathos, Greece", "Karpathos del nord, Grecia", "Hiking, trail running, nights out", "Escursionismo, trail running, notti fuori", "Almost a week, by invitation", "Quasi una settimana, su invito", "Fab hosts; an International Mountain Leader if and when needed", "Fab organizza; un International Mountain Leader se e quando serve"),
]


def programme_table(lang):
    i = 1 if lang == "it" else 0
    sfx = "-it" if lang == "it" else ""
    heads = ["Quando", "Viaggio", "Cosa", "Formato", "Chi guida"] if lang == "it" else ["When", "Trip", "What", "Format", "Who leads"]
    rows = [[f"<strong>{r[0 + i]}</strong>", f'<a href="{r[2]}{sfx}.html">{r[3 + i]}</a>', r[5 + i], r[7 + i], r[9 + i]] for r in PROGRAMME_27]
    return table(heads, rows)


plans27 = head("2027", "The Fab Rides programme for next year. Months for now; dates come after people.") + section("""
<div class="prose">
<h2>The Programme</h2>
<p>Long weekends in the mountains of Italy and the UK, two longer trips to North Karpathos, and a solo scouting trip to Bergen. Each trip has its own page: open it and tell us you&rsquo;re interested.</p>
</div>""" + programme_table("en")) + section("""
<div class="prose" id="walking">
<h2>Walking in 2027</h2>
<p>Alongside the trips above, we&rsquo;re adding walking days and journeys. In the UK, Fab leads them as a Mountain Leader. In Valtellina we walk as peers, with the trip&rsquo;s Field Guide, and there will be at least two summer dates.</p>
</div>""" + places([
    ("North Snowdonia", "UK &middot; Mountain Leader", "Mountain days and journeys in the north of Eryri."),
    ("Brecon Beacons", "UK &middot; Mountain Leader", "Long ridges and open hill days in South Wales."),
    ("Cairngorms", "Scotland &middot; Mountain Leader", "Walking on the high plateau, with wild camping where Scottish access rights allow it."),
    ("Lake District", "UK &middot; Mountain Leader", "Fell days and journeys in Cumbria."),
    ("Pizzo dei Tre Signori", "Valtellina &middot; Summer", "The summit named for the three powers whose borders once met on it."),
    ("Val Masino", "Valtellina &middot; Summer", "Walks in the granite valley below Val di Mello and the Masino peaks."),
]) + '<p class="note" data-gap>Dates come once we know who&rsquo;s coming. Email <a href="mailto:' + EMAIL + '?subject=Walking%202027">' + EMAIL + '</a> with the place in the subject. <a href="how-it-works.html">Who leads and who pays &rarr;</a></p>') + section("""
<div class="prose">
<h2>How It Works</h2>
<ul class="list">
<li><strong>Express your interest</strong> on the trip&rsquo;s page, by email. It&rsquo;s the start of a conversation, not a booking.</li>
<li><strong>Groups come together by invitation,</strong> so that everyone shares a similar ability, the same values and the same reason for going.</li>
<li><strong>Dates follow,</strong> once we know who&rsquo;s coming and when they&rsquo;re free.</li>
<li><strong>Costs are shared fairly and openly.</strong> You&rsquo;ll know what a trip costs, and what that covers, before you commit. <a href="how-it-works.html">Who leads and who pays &rarr;</a></li>
</ul>
</div>""") + section("""
<div class="callout"><h3>More to come</h3><p>Other trips will join this programme as they take shape. Get in touch to hear about them first.</p><a class="btn" href="join.html#contact">Get in Touch &rarr;</a></div>""")

plans27_it = head("2027", "Il programma di Fab Rides per l&rsquo;anno prossimo. Per ora i mesi; prima vengono le persone, poi le date.") + section("""
<div class="prose">
<h2>Il programma</h2>
<p>Weekend lunghi sulle montagne d&rsquo;Italia e del Regno Unito, due viaggi pi&ugrave; lunghi nel nord di Karpathos, e un viaggio esplorativo in solitaria a Bergen. Ogni viaggio ha la sua pagina: aprila e dicci che ti interessa.</p>
</div>""" + programme_table("it")) + section("""
<div class="prose" id="walking">
<h2>A piedi nel 2027</h2>
<p>Oltre ai viaggi qui sopra, aggiungiamo giornate e traversate a piedi. Nel Regno Unito le guida Fab come Mountain Leader. In Valtellina camminiamo da compagni, con la Field Guide del viaggio, e ci saranno almeno due date d&rsquo;estate.</p>
</div>""" + places([
    ("Nord di Snowdonia", "Regno Unito &middot; Mountain Leader", "Giornate e traversate in montagna nel nord di Eryri."),
    ("Brecon Beacons", "Regno Unito &middot; Mountain Leader", "Lunghe creste e giornate in collina aperta nel Galles del sud."),
    ("Cairngorms", "Scozia &middot; Mountain Leader", "Cammino sull&rsquo;altopiano, con il bivacco in tenda dove le regole di accesso scozzesi lo permettono."),
    ("Lake District", "Regno Unito &middot; Mountain Leader", "Giornate e traversate sui fell della Cumbria."),
    ("Pizzo dei Tre Signori", "Valtellina &middot; Estate", "La cima che prende il nome dai tre poteri i cui confini un tempo si incontravano lass&ugrave;."),
    ("Val Masino", "Valtellina &middot; Estate", "Camminate nella valle di granito sotto la Val di Mello e le cime del Masino."),
]) + '<p class="note" data-gap>Le date arrivano quando sappiamo chi viene. Scrivi a <a href="mailto:' + EMAIL + '?subject=A%20piedi%202027">' + EMAIL + '</a> con il posto nell&rsquo;oggetto. <a href="how-it-works-it.html">Chi guida e chi paga &rarr;</a></p>') + section("""
<div class="prose">
<h2>Come funziona</h2>
<ul class="list">
<li><strong>Manifesta il tuo interesse</strong> dalla pagina del viaggio, via email. &Egrave; l&rsquo;inizio di una conversazione, non una prenotazione.</li>
<li><strong>I gruppi si formano su invito,</strong> perch&eacute; tutti abbiano un livello simile, gli stessi valori e lo stesso motivo per partire.</li>
<li><strong>Le date arrivano dopo,</strong> quando sappiamo chi viene e quando &egrave; libero.</li>
<li><strong>I costi si dividono in modo equo e trasparente.</strong> Saprai quanto costa un viaggio, e cosa copre, prima di impegnarti. <a href="how-it-works-it.html">Chi guida e chi paga &rarr;</a></li>
</ul>
</div>""") + section("""
<div class="callout"><h3>Altri in arrivo</h3><p>Altri viaggi si aggiungeranno a questo programma man mano che prendono forma. Scrivici per saperlo per primo.</p><a class="btn" href="join-it.html#contact">Scrivici &rarr;</a></div>""")

notfound = head("Off the trail", "This page doesn&rsquo;t exist, or it moved when the site was rebuilt.") + section(
    '<div class="btn-row"><a class="btn" href="index.html">Back to Home</a><a class="btn ghost" href="join.html">Join Us</a></div>')

PAGES = {
    "index.html": ("Fab Rides", "We Ride. We Climb. We Explore. A community of outdoor enthusiasts, from Hampshire trails to Dolomite ridgelines.", home),
    "ride.html": ("Ride | Fab Rides", "Social mountain biking. No egos. No drop rides. Just good trails and better company.", ride),
    "climb.html": ("Climb | Fab Rides", "Indoor walls and outdoor crags. Building strength, technique, and trust, one move at a time.", climb),
    "ski.html": ("Ski | Fab Rides", "Winter adventures in the Alps. From resort days to backcountry ski touring.", ski),
    "where-we-gather.html": ("Where We Gather | Fab Rides", "Car parks, crags, trail heads, mountain huts: the geography of Fab Rides, from Winchester to Valtellina.", gather),
    "2027.html": ("2027 | Fab Rides", "Fab Rides in 2027: the trips we are planning, each with its own page.", plans27),
    "trip-karpathos-2027.html": ("North Karpathos 2027 | Fab Rides", "Two trips to the wild north of Karpathos in 2027, end of May and July to August. By expression of interest and invitation only.", karpathos27),
    "trip-bergen-2027.html": ("Bergen 2027 | Fab Rides", "A solo scouting trip around Bergen during One Ocean Week, April 2027. Climbers, trail runners and cyclists: tips welcome.", bergen27),
    "join.html": ("Join Us | Fab Rides", "No membership form. No subscription. Just show up and see if this feels like your kind of people.", join),
    "404.html": ("Page not found | Fab Rides", "Page not found.", notfound),
}



PLACE_UI = {
    "en": {"gather": "where-we-gather.html", "gather_label": "Where We Gather", "join": "join.html",
           "come": "Come along", "come_text": "Sessions and trips are announced in the Signal group. Get in touch and we&rsquo;ll add you.",
           "join_btn": "Join Us", "all": "All places",
           "fg_tag": "Field Guide", "fg_title": "Go on your own", "fg_text": "The Field Guide for {name} puts our routes by season, where to sleep and eat, the people we trust and the story of the place in one PDF: &pound;9, with next year&rsquo;s update free. It&rsquo;s in preparation.",
           "fg_btn": "Tell me when it&rsquo;s ready", "fg_all": "All Field Guides", "fg_page": "field-guides.html"},
    "it": {"gather": "where-we-gather-it.html", "gather_label": "Dove ci ritroviamo", "join": "join-it.html",
           "come": "Vieni con noi", "come_text": "Uscite e viaggi vengono annunciati nel gruppo Signal. Scrivici e ti aggiungiamo.",
           "join_btn": "Unisciti a noi", "all": "Tutti i posti",
           "fg_tag": "Field Guide", "fg_title": "Vai per conto tuo", "fg_text": "La Field Guide di {name} mette in un PDF i nostri percorsi per stagione, dove dormire e mangiare, le persone di cui ci fidiamo e la storia del posto: £9, con l&rsquo;aggiornamento dell&rsquo;anno dopo gratis. &Egrave; in preparazione.",
           "fg_btn": "Avvisami quando &egrave; pronta", "fg_all": "Tutte le Field Guide", "fg_page": "field-guides-it.html"},
}


def place_page(p, lang="en", key=None):
    u = PLACE_UI[lang]
    facts = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in p["facts"])
    body = (f'<div class="page-head"><div class="wrap"><p class="eyebrow"><a href="{u["gather"]}">{u["gather_label"]}</a></p>'
            f'<h1>{p["name"]}</h1><p>{p["tagline"]}</p></div></div>')
    if p.get("draft"):
        qs = "".join(f"<li>{q}</li>" for q in p["draft"])
        body += section(f'<div class="draft-note"><p class="eyebrow">Draft for Fab to review</p>'
                        f'<p>Questions to answer before this page goes live:</p><ul class="list">{qs}</ul></div>')
    body += section(f'<dl class="facts">{facts}</dl>')
    prose = "".join(f"<h2>{h}</h2>" + "".join(f"<p>{x}</p>" for x in paras) for h, paras in p["sections"])
    body += section(f'<div class="prose">{prose}</div>')
    if key in field_guides.GUIDE_PLACES:
        subj = "Field%20Guide%3A%20" + p["name"].replace(" ", "%20").replace("&rsquo;", "%27")
        body += section(f'<div class="notice"><p class="eyebrow">{u["fg_tag"]}</p><h2>{u["fg_title"]}</h2>'
                        f'<p>{u["fg_text"].format(name=p["name"])}</p>'
                        f'<div class="btn-row"><a class="btn" href="mailto:{EMAIL}?subject={subj}">{u["fg_btn"]} &rarr;</a>'
                        f'<a class="btn ghost" href="{u["fg_page"]}">{u["fg_all"]}</a></div></div>')
    body += section(f'<div class="callout"><h3>{u["come"]}</h3><p>{u["come_text"]}</p>'
                    f'<div class="btn-row"><a class="btn" href="{u["join"]}">{u["join_btn"]} &rarr;</a>'
                    f'<a class="btn ghost" href="{u["gather"]}">{u["all"]}</a></div></div>')
    return body


for key, p in PLACES.items():
    PAGES[f"place-{key}.html"] = (f'{p["name"]} | Fab Rides', p["tagline"].replace("&rsquo;", "’"), place_page(p, "en", key))

# ---------------- Italian twins ----------------
helpers_it = SimpleNamespace(
    head=head, section=section, table=table, HERO=HERO, HERO_SRCSET=HERO_SRCSET, FFFN=FFFN, EMAIL=EMAIL,
    places=lambda items: places(items, "it"),
    winter_notice=lambda href: winter_notice(href, "it"),
    rhythm_note=lambda: rhythm_note("it"),
)
trips_en, trips_it = trips_2027.build(SimpleNamespace(trip_head=trip_head, section=section, EMAIL=EMAIL))
PAGES.update(trips_en)
how_en, how_it = how_it_works.build(SimpleNamespace(head=head, section=section, table=table, EMAIL=EMAIL))
PAGES.update(how_en)
fg_en, fg_it = field_guides.build(SimpleNamespace(head=head, section=section, EMAIL=EMAIL, PLACES=PLACES, PLACES_IT=PLACES_IT))
PAGES.update(fg_en)
fan_en, fan_it = fanurio.build(SimpleNamespace(head=head, section=section, EMAIL=EMAIL, FFFN=FFFN))
PAGES.update(fan_en)
PAGES_IT = pages_it.build(helpers_it)
PAGES_IT.update(trips_it)
PAGES_IT.update(how_it)
PAGES_IT.update(fg_it)
PAGES_IT.update(fan_it)
PAGES_IT.update({
    "2027-it.html": ("2027 | Fab Rides", "Fab Rides nel 2027: i viaggi che stiamo preparando, ognuno con la sua pagina.", plans27_it),
    "trip-karpathos-2027-it.html": ("Karpathos del nord 2027 | Fab Rides", "Due viaggi nel nord selvaggio di Karpathos nel 2027, a fine maggio e tra luglio e agosto. Su manifestazione di interesse e solo su invito.", karpathos27_it),
    "trip-bergen-2027-it.html": ("Bergen 2027 | Fab Rides", "Un viaggio esplorativo in solitaria intorno a Bergen durante la One Ocean Week, aprile 2027. Arrampicatori, trail runner e ciclisti: consigli benvenuti.", bergen27_it),
})
for key, p in PLACES_IT.items():
    PAGES_IT[f"place-{key}-it.html"] = (f'{p["name"]} | Fab Rides', p["tagline"], place_page(p, "it", key))

# Every English page except 404 must have an Italian twin, and the other way round.
missing = sorted({it_slug(s) for s in PAGES if s != "404.html"} ^ set(PAGES_IT))
assert not missing, f"English and Italian pages out of step: {missing}"

for slug, (title, desc, body) in PAGES.items():
    (OUT / slug).write_text(page(slug, title, desc, body), encoding="utf-8")
for slug, (title, desc, body) in PAGES_IT.items():
    (OUT / slug).write_text(page(slug, title, desc, body, "it"), encoding="utf-8")

# Old WordPress URLs with trailing slash / feeds -> new pages (Cloudflare Pages _redirects syntax)
(OUT / "_redirects").write_text("""/feed / 301
/wp-admin / 301
/wp-login.php / 301
""", encoding="utf-8")
(OUT / "_headers").write_text("""/*
  Content-Security-Policy: default-src 'none'; style-src 'self'; font-src 'self'; img-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=(), interest-cohort=()
  X-Frame-Options: DENY
/assets/*
  Cache-Control: public, max-age=604800
""", encoding="utf-8")
print("built", sorted(p.name for p in OUT.rglob("*") if p.is_file()))
