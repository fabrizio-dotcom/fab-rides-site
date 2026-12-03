#!/usr/bin/env python3
"""Builds the Fab Rides static site into ../site/ (shared header/footer, 6 pages + one page per place).
Place content lives in tools/places.py.
site/assets/site.css is edited by hand; every HTML page is generated from this file."""
from pathlib import Path

from types import SimpleNamespace

import pages_it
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

NAV = ["index.html", "ride.html", "climb.html", "ski.html", "where-we-gather.html", "join.html"]

# English is the main version. Every page has an Italian twin with the same name plus "-it"
# (ride.html -> ride-it.html); the EN/IT button in the menu switches between the two.
T = {
    "en": {"html_lang": "en-GB", "skip": "Skip to content", "menu": "Menu", "menu_label": "Show menu",
           "nav": ["Home", "Ride", "Climb", "Ski", "Where We Gather", "Join Us"], "field_notes": "Field Notes",
           "switch_code": "IT", "switch_lang": "it", "switch_label": "Leggi questa pagina in italiano",
           "footer": "&copy; 2026 Fab Rides &middot; Winchester &amp; the Alps &middot; Run by Fab Campaigns Ltd, registered in England and Wales, company no. 10302961",
           "touch": "Get in touch", "fffn": "Fab&rsquo;s Friday Field Notes"},
    "it": {"html_lang": "it", "skip": "Vai al contenuto", "menu": "Menu", "menu_label": "Mostra il menu",
           "nav": ["Home", "Bici", "Arrampicata", "Sci", "Dove ci ritroviamo", "Unisciti a noi"], "field_notes": "Field Notes",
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
    links = "\n".join(
        f'        <li><a href="{sfx(h)}"{cur if sfx(h) == slug else ""}>{label}</a></li>' for h, label in zip(NAV, t["nav"]))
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
<div class="prose">
<h2>What We Believe</h2>
<p>The most profound insights arrive in motion. Not in meeting rooms. Not on screens. Through the physical reality of shared effort: grinding up a climb together, belaying someone through their crux move, reading the mountain before the weather turns.</p>
<p>Fab Rides isn&rsquo;t a club, and it isn&rsquo;t about making money. There are no clients here, only fellow adventurers. What we trade is time, effort and stories. <em>Pochi ma buoni.</em> Few but good.</p>
<blockquote>Real adventure takes you out of your comfort zone with no idea of what the outcome will be.</blockquote>
</div>""") + section("""
<h2>What We Do</h2>
<div class="grid">
  <div class="card"><h3>Ride</h3><p>Mountain biking across Hampshire, Surrey Hills, and the Dolomites. Social first, performance second.</p><a class="more" href="ride.html">Explore &rarr;</a></div>
  <div class="card"><h3>Climb</h3><p>Indoor walls and outdoor crags from Swanage to the Alps. All abilities, no ego.</p><a class="more" href="climb.html">Explore &rarr;</a></div>
  <div class="card"><h3>Ski</h3><p>Winter adventures in Valtellina and the wider Alps. Groomers, touring, fresh lines.</p><a class="more" href="ski.html">Explore &rarr;</a></div>
</div>""") + section("<h2>Our Rhythm</h2>" + rhythm_note() + table(["When", "What", "Who"], [
    ["<strong>Mon, Wed, Fri evenings</strong>", "Indoor climbing at Parthian Southampton", "All levels"],
    ["<strong>Friday mornings</strong>", "Local MTB loop", "Regulars, flexible schedules"],
    ["<strong>Saturdays</strong>", "Main community ride: Surrey Hills, QECP, destination days", "Open to all"],
    ["<strong>Sunday mornings</strong>", "Family-friendly rides, gentler pace, post-ride coffee", "Families, newer riders"],
    ["<strong>Seasonal trips</strong>", "Valtellina (Easter to October), Dolomites (May to July), ski touring (January and April), further afield", "Open to all"],
]) + """
<p data-gap>No booking systems. Just an invitation to join.</p>
<p>For now, Fab Rides runs under Fab Campaigns Ltd. We&rsquo;re deciding whether to keep it that way or give Fab Rides a structure of its own, and we&rsquo;ll share the decision here.</p>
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
    ("Valtellina, Alps", "Community trips", "Our Alpine base. 50+ routes, proper mountain terrain. Community trips from Easter to October. Open to all."),
]) + '<p class="note" data-gap>We&rsquo;ve also raced Wines2Whales in South Africa and ridden the Dolomites. Fab Riders have a broad horizon.</p>') + section("""
<div class="prose">
<h2>What&rsquo;s Coming: Cyclocross</h2>
<p>The next frontier, and something I want to explore with my daughters. Mud, barriers, dismounts, laughter. Technical enough to be interesting, forgiving enough to try. Watch this space.</p>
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
<p>I&rsquo;m currently climbing at 6c onsight and 7a+ redpoint, working toward 7b onsight as a 2026 goal, with 8a redpoint on the longer horizon. I&rsquo;m a qualified Mountain Leader, working towards the Rock Climbing Instructor award and logging days for my International Mountain Leader. Next year&rsquo;s trips to Bergen and Karpathos, and days in the Alps like this year&rsquo;s via ferratas and wild camps in the Schiara, are part of that log. I share this not as credentials but as context: I&rsquo;m on a journey too, and you&rsquo;re welcome to join wherever you are on yours.</p>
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
    ("Bormio", "Resort + Touring", "Long vertical drop, great piste variety, and serious off-piste when conditions are right. Our main resort base for January trips."),
    ("Livigno", "Resort", "High altitude resort with reliable snow. Good for intermediate and advanced skiers. Accessible from Valtellina for a day trip."),
    ("Valle dei Forni", "Ski touring", "Above Santa Caterina, the Valle dei Forni opens onto some of the best ski touring routes in Europe. That&rsquo;s what brings us here."),
    ("Backcountry Touring", "Earn your turns", "Alpine touring terrain across the Valtellina valley. Requires touring setup and avalanche safety gear. Smaller groups, bigger rewards."),
]) + '<p data-gap>Community trips typically run in <strong>January</strong> and <strong>April</strong>.</p>') + section("""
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
</div>""") + section("<h2>South East England</h2>" + places([
    ("Queen Elizabeth Country Park", "MTB &middot; Hampshire", "Our local anchor. Flow trails, pump track, and enduro descents. The Friday morning default and regular Sunday venue. Car park meetup, confirmed per ride via Signal."),
    ("Surrey Hills", "MTB &middot; Surrey", "Saturday destination rides. Box Hill, Leith Hill, Holmbury: serious singletrack in beautiful woodland. Carpools arranged from Winchester. One of our most-visited spots."),
    ("Portland", "Climbing &middot; Dorset", "World-class sport climbing on Dorset limestone. Sea cliffs, hard routes, extraordinary setting. Day trips when conditions are good."),
    ("Swanage", "Climbing &middot; Dorset", "Coastal limestone with something for every grade. Beautiful setting, varied climbing. A community favourite for outdoor days."),
    ("Parthian Southampton", "Indoor &middot; Year-round", "Monday, Wednesday and Friday evenings. Graded walls for all abilities, and where most new climbers start with us before moving outside."),
])) + section("""<h2>The Alps, Valtellina Base</h2>
<p class="prose">The Alps aren&rsquo;t a destination we visit occasionally. They&rsquo;re part of how Fab Rides thinks and moves. We have a base in Valtellina, near Lake Como, and in the Dolomites, which anchors our seasonal community trips.</p>""" + places([
    ("Valtellina and Val di Mello", "MTB + Climbing", "Over 50 MTB routes in the valley and the peaks around it. Three kinds of rock: granite in Val di Mello, the purple-red Verrucano of Valgerola, and limestone at Lake Como. Trips from Easter to October."),
    ("Valgerola / Val Tartano / Spluga / Maloja", "Skiing", "World-class skiing without the overcrowded resorts. January and April community trips. Ski touring terrain that rivals anywhere in the Alps."),
    ("Dolomites", "Climbing + MTB + Skiing", "Pale di San Martino. Tre Cime di Lavaredo. Iconic terrain for multi-day climbing and enduro riding. Where the adventures scale up."),
    ("Lake Como", "Climbing + Hiking", "Limestone climbing and multi-pitch around Lecco, the Sentiero del Viandante along the shore, and walks that end at good restaurants above Dervio, Bellano and Varenna."),
])) + section("""<h2>New Horizons</h2>
<p class="prose">We&rsquo;re always looking for the next place worth sharing.</p>""" + places([
    ("Bergen, Norway", "Exploring now", "We&rsquo;re exploring the mountains and fjords around Bergen. Watch this space."),
    ("North Karpathos and Saria, Greece", "Next year", "Our first two trips are planned for next year: hiking, scrambling and living fully at the wild northern end of Karpathos and on Saria, the small island just across the channel."),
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
    ["<strong>Seasonal trips</strong>", "Alps, Dolomites, international adventures", "Valtellina, South Africa, beyond", "Open to all"],
]) + '<p class="note" data-gap>Sessions confirmed mid-week via <a href="https://signal.org">Signal</a>. Get in touch and we&rsquo;ll add you to the group.</p>') + section("""
<div class="prose">
<h2>Taking Part</h2>
<p>Mountain biking, climbing, scrambling and ski touring carry a risk of injury, and in the mountains, worse. Everyone who joins us takes part at their own risk and is responsible for their own safety, kit and decisions. Please be honest with us about your experience and fitness, so we can suggest the right day.</p>
<p>Fab Rides days are informal. We share skills and experience as friends; none of it is professional guiding or instruction unless we tell you so in writing. Children take part with a parent or guardian who stays responsible for them.</p>
<p>Make sure you&rsquo;re insured for what you plan to do, including mountain rescue when we&rsquo;re abroad.</p>
<h3>Costs, kept honest</h3>
<p>Fab Rides isn&rsquo;t here to make a profit. When a day or a trip has real costs, we share them fairly and openly: travel, accommodation, guides when we use them, and the training that keeps us safe. You&rsquo;ll know what something costs, and what that covers, before you commit. Covering those costs keeps Fab Rides going. Creating value for the people who come along is the reason we do it.</p>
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

notfound = head("Off the trail", "This page doesn&rsquo;t exist, or it moved when the site was rebuilt.") + section(
    '<div class="btn-row"><a class="btn" href="index.html">Back to Home</a><a class="btn ghost" href="join.html">Join Us</a></div>')

PAGES = {
    "index.html": ("Fab Rides", "We Ride. We Climb. We Explore. A community of outdoor enthusiasts, from Hampshire trails to Dolomite ridgelines.", home),
    "ride.html": ("Ride | Fab Rides", "Social mountain biking. No egos. No drop rides. Just good trails and better company.", ride),
    "climb.html": ("Climb | Fab Rides", "Indoor walls and outdoor crags. Building strength, technique, and trust, one move at a time.", climb),
    "ski.html": ("Ski | Fab Rides", "Winter adventures in the Alps. From resort days to backcountry ski touring.", ski),
    "where-we-gather.html": ("Where We Gather | Fab Rides", "Car parks, crags, trail heads, mountain huts: the geography of Fab Rides, from Winchester to Valtellina.", gather),
    "join.html": ("Join Us | Fab Rides", "No membership form. No subscription. Just show up and see if this feels like your kind of people.", join),
    "404.html": ("Page not found | Fab Rides", "Page not found.", notfound),
}



PLACE_UI = {
    "en": {"gather": "where-we-gather.html", "gather_label": "Where We Gather", "join": "join.html",
           "come": "Come along", "come_text": "Sessions and trips are announced in the Signal group. Get in touch and we&rsquo;ll add you.",
           "join_btn": "Join Us", "all": "All places"},
    "it": {"gather": "where-we-gather-it.html", "gather_label": "Dove ci ritroviamo", "join": "join-it.html",
           "come": "Vieni con noi", "come_text": "Uscite e viaggi vengono annunciati nel gruppo Signal. Scrivici e ti aggiungiamo.",
           "join_btn": "Unisciti a noi", "all": "Tutti i posti"},
}


def place_page(p, lang="en"):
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
    body += section(f'<div class="callout"><h3>{u["come"]}</h3><p>{u["come_text"]}</p>'
                    f'<div class="btn-row"><a class="btn" href="{u["join"]}">{u["join_btn"]} &rarr;</a>'
                    f'<a class="btn ghost" href="{u["gather"]}">{u["all"]}</a></div></div>')
    return body


for key, p in PLACES.items():
    PAGES[f"place-{key}.html"] = (f'{p["name"]} | Fab Rides', p["tagline"].replace("&rsquo;", "’"), place_page(p))

# ---------------- Italian twins ----------------
helpers_it = SimpleNamespace(
    head=head, section=section, table=table, HERO=HERO, HERO_SRCSET=HERO_SRCSET, FFFN=FFFN, EMAIL=EMAIL,
    places=lambda items: places(items, "it"),
    winter_notice=lambda href: winter_notice(href, "it"),
    rhythm_note=lambda: rhythm_note("it"),
)
PAGES_IT = pages_it.build(helpers_it)
for key, p in PLACES_IT.items():
    PAGES_IT[f"place-{key}-it.html"] = (f'{p["name"]} | Fab Rides', p["tagline"], place_page(p, "it"))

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
