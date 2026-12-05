"""Field Guides: what we know about each place, written down and sold on its own, without a trip.
English and Italian. tools/build.py calls build(h) and adds both pages, and uses GUIDE_PLACES
to put a Field Guide box on each of those place pages.
The draft-note box lists Fabrizio's open decisions; tools/check.py fails until it is removed."""

# Places that get a Place Field Guide (keys of PLACES in tools/places.py), in the order shown.
GUIDE_PLACES = [
    "valtellina-ski-touring", "valle-dei-forni", "valtellina", "lake-como", "dolomites", "bormio", "livigno",
    "portland", "swanage", "surrey-hills", "qecp", "winchester",
]

DRAFT_EN = """<div class="draft-note"><p class="eyebrow">Draft for Fab to review</p>
<p>Decisions to take before this page goes live:</p>
<ul class="list">
<li>Price of a Place Field Guide (suggested &pound;9) and of a region collection, for example all of Valtellina (suggested &pound;20)?</li>
<li>Which three guides come first, and when are they ready? Suggested: Valtellina ski touring, Lake Como and Lecco, Swanage.</li>
<li>Payment: a SumUp link per guide (needs your approval of the payment domain), or pay by email request for now?</li>
<li>Do buyers get the next year&rsquo;s update free?</li>
</ul></div>"""

DRAFT_IT = """<div class="draft-note"><p class="eyebrow">Bozza da rivedere per Fab</p>
<p>Decisioni da prendere prima che questa pagina vada online:</p>
<ul class="list">
<li>Prezzo di una Field Guide di un posto (consigliato £9) e di una raccolta per regione, per esempio tutta la Valtellina (consigliato £20)?</li>
<li>Quali tre guide escono per prime, e quando sono pronte? Consigliate: Valtellina scialpinismo, Lago di Como e Lecco, Swanage.</li>
<li>Pagamento: un link SumUp per ogni guida (serve la tua approvazione del dominio di pagamento), o per ora su richiesta via email?</li>
<li>Chi compra riceve gratis l&rsquo;aggiornamento dell&rsquo;anno dopo?</li>
</ul></div>"""


def build(h):
    head, section, EMAIL, PLACES, PLACES_IT = h.head, h.section, h.EMAIL, h.PLACES, h.PLACES_IT

    def facts(items):
        return '<dl class="facts">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in items) + "</dl>"

    def mailto(name, lang):
        word = "Field%20Guide%3A%20"
        return f"mailto:{EMAIL}?subject={word}{name.replace(' ', '%20').replace('&rsquo;', '%27')}"

    def guide_cards(lang):
        places = PLACES_IT if lang == "it" else PLACES
        sfx = "-it" if lang == "it" else ""
        tag = "In preparazione" if lang == "it" else "In preparation"
        ask = "Avvisami" if lang == "it" else "Tell me when it&rsquo;s ready"
        regions = [("Alpi" if lang == "it" else "The Alps", GUIDE_PLACES[:7]), ("Regno Unito" if lang == "it" else "The UK", GUIDE_PLACES[7:])]
        out = ""
        for title, keys in regions:
            cards = "".join(
                f'<div class="card place"><span class="tag">{tag}</span><h4><a href="place-{k}{sfx}.html">{places[k]["name"]}</a></h4>'
                f'<p>{places[k]["tagline"]}</p><a class="more" href="{mailto(places[k]["name"], lang)}">{ask} &rarr;</a></div>'
                for k in keys)
            out += f'<h3 data-gap>{title}</h3><div class="grid">{cards}</div>'
        return out

    en = head("Field Guides", "Everything we know about a place, written down. Go on your own, go better prepared, and keep Fab Rides going.") \
        + section(DRAFT_EN) + section(facts([
            ("Written by us", "From our own days on the hill, not from the internet."),
            ("One place, one guide", "Every place we know well gets its own."),
            ("Updated every year", "Conditions, huts and people change. So does the guide."),
            ("No trip needed", "Buy it, and go when it suits you."),
        ])) + section("""
<h2>Two Kinds of Guide</h2>
<div class="grid">
  <div class="card place"><span class="tag">For anyone</span><h4>Place Field Guide</h4><p>A guide to one place, sold on its own. Our best routes by season, how to get there, where to sleep and eat, the people we trust, and the story behind the names on the map.</p></div>
  <div class="card place"><span class="tag">For each trip</span><h4>Trip Field Guide</h4><p>Written for one trip, with the plan for those days, the timings and the bad-weather options. Everyone coming on a trip where we go as peers buys it, for every trip. <a href="how-it-works.html">How it works &rarr;</a></p></div>
</div>""") + section("""<h2>What&rsquo;s Inside a Place Field Guide</h2>""" + facts([
            ("Routes by season", "The days we come back for, with our own notes on timing, grade and conditions."),
            ("Getting there", "Trains, roads, parking, and the last stretch on foot."),
            ("Where to sleep and eat", "Huts, rifugi, the hotel by the harbour, the trattoria that stays open late."),
            ("The people we trust", "Local guides, mechanics, hut keepers, the bar that knows the weather."),
            ("The story of the place", "Why the terraces are there, who built the mule paths, what the names mean, and the wine made on the steepest slopes."),
            ("Safety", "Where the bulletins are, who to call, what to carry, when to turn back."),
            ("Maps", "Our routes as GPX files, ready for your phone or watch."),
        ])) + section("""
<div class="prose">
<h2>Why Buy One</h2>
<p>Every guide pays for the days spent scouting and writing it, and for Fab&rsquo;s training as a leader and instructor. Buying one is the simplest way to support Fab Rides without coming on a trip. It also makes a good present for someone who has been talking about that place for years.</p>
<p>The wine pages of each Valtellina and Dolomites guide point to the small producers we buy from at <a href="https://fab-wines.co.uk">Fab Wines</a>.</p>
</div>""") + section("<h2>Guides in Preparation</h2><p class=\"prose\">Tell us which one you want, and we&rsquo;ll let you know when it&rsquo;s ready.</p>" + guide_cards("en")) + section(f"""
<div class="callout"><h3>Know a place we should write up?</h3><p>Tell us where, and why. The best guides start with someone saying &ldquo;you have to go there&rdquo;.</p><div class="btn-row"><a class="btn" href="mailto:{EMAIL}?subject=Field%20Guides">Email Fab Rides &rarr;</a><a class="btn ghost" href="where-we-gather.html">Where We Gather</a></div></div>""")

    it = head("Field Guide", "Tutto quello che sappiamo di un posto, messo per iscritto. Vai da solo, vai preparato, e aiuta Fab Rides ad andare avanti.") \
        + section(DRAFT_IT) + section(facts([
            ("Scritte da noi", "Dalle nostre giornate in montagna, non da internet."),
            ("Un posto, una guida", "Ogni posto che conosciamo bene ha la sua."),
            ("Aggiornate ogni anno", "Condizioni, rifugi e persone cambiano. Anche la guida."),
            ("Nessun viaggio richiesto", "La compri, e vai quando ti va."),
        ])) + section("""
<h2>Due tipi di guida</h2>
<div class="grid">
  <div class="card place"><span class="tag">Per tutti</span><h4>Field Guide di un posto</h4><p>Una guida a un posto, venduta da sola. I nostri percorsi migliori per stagione, come arrivarci, dove dormire e mangiare, le persone di cui ci fidiamo, e la storia dietro i nomi sulla carta.</p></div>
  <div class="card place"><span class="tag">Per ogni viaggio</span><h4>Field Guide del viaggio</h4><p>Scritta per un viaggio, con il programma di quei giorni, i tempi e le alternative se il tempo cambia. Chi viene in un viaggio da compagni la compra, per ogni viaggio. <a href="how-it-works-it.html">Come funziona &rarr;</a></p></div>
</div>""") + section("""<h2>Cosa c’è in una Field Guide di un posto</h2>""" + facts([
            ("Percorsi per stagione", "Le giornate per cui torniamo, con le nostre note su tempi, difficoltà e condizioni."),
            ("Come arrivarci", "Treni, strade, parcheggi, e l’ultimo tratto a piedi."),
            ("Dove dormire e mangiare", "Rifugi, l’albergo sul porto, la trattoria che chiude tardi."),
            ("Le persone di cui ci fidiamo", "Guide locali, meccanici, rifugisti, il bar che sa che tempo farà."),
            ("La storia del posto", "Perché ci sono i terrazzamenti, chi ha costruito le mulattiere, cosa vogliono dire i nomi, e il vino che nasce sui pendii più ripidi."),
            ("Sicurezza", "Dove trovare i bollettini, chi chiamare, cosa portare, quando tornare indietro."),
            ("Mappe", "I nostri percorsi in GPX, pronti per il telefono o l’orologio."),
        ])) + section("""
<div class="prose">
<h2>Perché comprarne una</h2>
<p>Ogni guida paga i giorni passati a esplorare e a scriverla, e la formazione di Fab come leader e istruttore. Comprarne una è il modo più semplice per sostenere Fab Rides senza venire in viaggio. Ed è un bel regalo per chi parla di quel posto da anni.</p>
<p>Le pagine sul vino delle guide della Valtellina e delle Dolomiti rimandano ai piccoli produttori da cui compriamo, su <a href="https://fab-wines.co.uk">Fab Wines</a>.</p>
</div>""") + section("<h2>Guide in preparazione</h2><p class=\"prose\">Dicci quale vuoi, e ti avvisiamo quando è pronta.</p>" + guide_cards("it")) + section(f"""
<div class="callout"><h3>Conosci un posto da raccontare?</h3><p>Dicci dove, e perché. Le guide migliori cominciano con qualcuno che dice &ldquo;devi andarci&rdquo;.</p><div class="btn-row"><a class="btn" href="mailto:{EMAIL}?subject=Field%20Guide">Scrivici &rarr;</a><a class="btn ghost" href="where-we-gather-it.html">Dove ci ritroviamo</a></div></div>""")

    return (
        {"field-guides.html": ("Field Guides | Fab Rides", "Place Field Guides: our routes by season, where to sleep and eat, the people we trust and the story of each place. Sold on their own.", en)},
        {"field-guides-it.html": ("Field Guide | Fab Rides", "Le Field Guide dei posti: percorsi per stagione, dove dormire e mangiare, le persone di cui ci fidiamo e la storia di ogni posto. Vendute da sole.", it)},
    )
