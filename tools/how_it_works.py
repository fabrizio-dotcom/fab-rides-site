"""How Fab Rides works: who leads, who pays and where the money goes, for every kind of day.
English and Italian. tools/build.py calls build(h) and adds both pages.
Decisions confirmed by Fabrizio on 5 Dec 2026."""

def build(h):
    head, section, EMAIL = h.head, h.section, h.EMAIL
    subject = "Fab%20Rides%20costs"

    def card(tag, title, example, pay, pay_word):
        return (f'<div class="card place"><span class="tag">{tag}</span><h4>{title}</h4>'
                f'<p class="note">{example}</p><p><strong>{pay_word}</strong> {pay}</p></div>')

    def group(title, intro, cards):
        return f'<h3 data-gap>{title}</h3><p class="prose">{intro}</p><div class="grid">{"".join(cards)}</div>'

    def facts(items):
        return '<dl class="facts">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in items) + "</dl>"

    # ---------------- English ----------------
    P = "You pay:"
    FG = "the trip&rsquo;s Field Guide"
    en = head("How Fab Rides Works", "Free when we&rsquo;re local. Shared and open when we travel. Who leads, who pays, and where the money goes.") \
        + section(facts([
            ("Close to home", "Free. Always has been."),
            ("Before you commit", "Every cost on one sheet."),
            ("Guides and leaders", "Paid their full rate."),
            ("A share back", "&pound;5 a day each to mountain rescue or trail builders."),
        ])) + section("<h2>Four Ways We Go Out</h2>"
        + group("Free", "Most of what we do costs nothing.", [
            card("We go as friends", "Local rides and sessions", "Friday MTB loop, evenings at Parthian", "nothing, apart from your own wall entry.", P),
            card("Two partners", "Fab and one partner", "A climbing weekend in Lecco, Portland or Swanage", "your own costs.", P),
            card("Fab alone", "Solo scouting", "Bergen, April 2027", "nothing. Fab pays his own way.", P),
        ])
        + group("Fab leads", "Inside Fab&rsquo;s own qualifications, in the UK.", [
            card("Mountain Leader", "Walking days and journeys", "North Snowdonia, the Brecon Beacons, the Cairngorms and the Lake District: day walks and multi-day journeys, camping where it&rsquo;s legal", "from &pound;200 a day for the group, up to six, plus shared costs. The day rate covers the planning.", P),
            card("Level 2 MTB Leader", "Bike days further from home", "Day or weekend rides beyond our local loops", "shared costs, the planning fee, and &pound;5 a day each for the trail builders.", P),
        ])
        + group("We go as peers, with a Field Guide", "Nobody is paid to lead. Fab plans each trip and writes it up in a Field Guide. Each of us buys it, for every trip.", [
            card("Two to four of us", "Ski touring, climbing and via ferrata abroad", "Valgerola, Valle dei Forni, Lecco, Schiara. Fab decides with you before the trip, by the objective and the group&rsquo;s experience", f"shared costs and {FG}.", P),
            card("Fab and one partner", "Mountain trad in Snowdonia", "Agrippa on Craig yr Ysfa. Anyone else climbs with a hired instructor", f"your own costs and {FG}; the instructor&rsquo;s fee is shared by those who climb with them.", P),
            card("Fab hosts", "Walking trips abroad", "North Karpathos. An International Mountain Leader joins if and when the trip needs one", f"shared costs and {FG}, plus the leader&rsquo;s fee if and when one joins.", P),
        ])
        + group("A guide leads", "When the objective is beyond what we can do as peers, and always when five or more of us go onto technical terrain abroad.", [
            card("Local guida alpina, Fab assists", "Ski touring, climbing and via ferrata abroad", "A bigger weekend in the Alps, or a harder objective", "the guide&rsquo;s fee shared across the group, shared costs, the planning fee and &pound;5 a day each for the local mountain rescue.", P),
        ])) + section("""<h2>What&rsquo;s on a Cost Sheet</h2>
<p class="prose">Every organised trip comes with a cost sheet before you commit.</p>""" + facts([
            ("Travel and stay", "Transfers and accommodation, at cost."),
            ("Guide or leader", "Their full rate, split across the group."),
            ("Planning fee", "10%, only when a professional leads or on UK bike days Fab leads. It pays for planning, never for guiding."),
            ("Field Guide", "On peer trips: a PDF written for that trip, with the route, timings, maps, logistics, where to sleep and the bad-weather options. Each trip has its own, because the days, the conditions and the plan change every time, so everyone coming buys it for every trip, even to a place we&rsquo;ve been before. Anyone else can buy it too, and it doesn&rsquo;t book a place. It&rsquo;s how the planning is paid for. <a href=\"field-guides.html\">Field Guides &rarr;</a>"),
            ("Donation", "&pound;5 per person per day: the Soccorso Alpino in Italy, a mountain rescue team at home, or the trail builders on bike days."),
        ])) + section("""
<div class="prose">
<h2>Where the Money Goes</h2>
<p>The planning fee and the Field Guides are paid to Fab Campaigns Ltd, which runs Fab Rides for now. They go into Fab&rsquo;s training: the Rock Climbing Instructor award, the International Mountain Leader, the British Cycling Level 3 Mountain Bike Leader, first aid and insurance. Every day Fab spends assisting a guide is a day he learns and logs.</p>
<h2>Why We Charge at All</h2>
<p>For years I&rsquo;ve organised trips for friends at cost, and often below it. A comparable guided trip costs many times more. That gap isn&rsquo;t fair on the local guides, who know these mountains better than anyone. It isn&rsquo;t fair on the friends who come home feeling they owe me something. Paying the guide properly, showing every cost and putting a small share back into training and rescue keeps it fair for everyone.</p>
<h2>Qualifications</h2>
<p>Fab is a qualified Mountain Leader and a British Cycling Level 2 Mountain Bike Leader. The Mountain Leader award covers walking days in the hills and mountains of the UK and Ireland in summer conditions. He has done the training for the Mountain Bike Leader Level 3, and is working towards the Rock Climbing Instructor award and the International Mountain Leader. Until he holds them, a qualified professional leads anything beyond his current awards.</p>
<p>Paid days begin once our 2027 insurance and memberships are confirmed. Until then, everything on the <a href="2027.html">2027 programme</a> is an expression of interest.</p>
<h2>Giving Back</h2>
<p>If Fab Rides has given you something and you&rsquo;d like to give back, you can contribute to the training fund. Tell us and we&rsquo;ll explain how. Prefer to give your time? Help plan a trip, scout a route, or bring a friend who&rsquo;ll love it.</p>
<p>Before any day out, read <a href="join.html">Taking Part</a> on the Join page.</p>
</div>""") + section(f"""
<div class="callout"><h3>Questions about costs?</h3><p>Ask before you commit. Email <a href="mailto:{EMAIL}?subject={subject}"><code>{EMAIL}</code></a>.</p><div class="btn-row"><a class="btn" href="mailto:{EMAIL}?subject={subject}">Ask Us &rarr;</a><a class="btn ghost" href="2027.html">The 2027 programme</a></div></div>""")

    # ---------------- Italiano ----------------
    P = "Paghi:"
    FG = "la Field Guide del viaggio"
    it = head("Come funziona Fab Rides", "Gratis quando siamo vicino a casa. Condiviso e trasparente quando viaggiamo. Chi guida, chi paga, e dove vanno i soldi.") \
        + section(facts([
            ("Vicino a casa", "Gratis. Come sempre."),
            ("Prima di impegnarti", "Ogni costo su un unico foglio."),
            ("Guide e leader", "Pagati alla loro tariffa piena."),
            ("Una parte restituita", "£5 a testa al giorno al soccorso in montagna o a chi costruisce i sentieri."),
        ])) + section("<h2>Quattro modi di uscire</h2>"
        + group("Gratis", "Quasi tutto quello che facciamo non costa niente.", [
            card("Usciamo da amici", "Uscite e sessioni vicino a casa", "Giro in MTB del venerdì, serate al Parthian", "niente, a parte il tuo ingresso in palestra.", P),
            card("Due compagni", "Fab e un compagno", "Un weekend di arrampicata a Lecco, Portland o Swanage", "i tuoi costi.", P),
            card("Fab da solo", "Esplorazione in solitaria", "Bergen, aprile 2027", "niente. Fab paga per sé.", P),
        ])
        + group("Guida Fab", "Dentro le qualifiche di Fab, nel Regno Unito.", [
            card("Mountain Leader", "Giornate e traversate a piedi", "Nord di Snowdonia, Brecon Beacons, Cairngorms e Lake District: giornate di cammino e traversate di più giorni, in tenda dove è permesso", "da £200 al giorno per il gruppo, fino a sei persone, più i costi condivisi. La tariffa copre l’organizzazione.", P),
            card("MTB Leader Level 2", "Bici lontano da casa", "Giornate o weekend oltre i nostri giri abituali", "costi condivisi, il 10% per l’organizzazione, e £5 a testa al giorno per chi costruisce i sentieri.", P),
        ])
        + group("Andiamo da compagni, con una Field Guide", "Nessuno è pagato per guidare. Fab organizza ogni viaggio e lo mette per iscritto in una Field Guide. Ognuno la compra, per ogni viaggio.", [
            card("Da due a quattro", "Scialpinismo, arrampicata e vie ferrate all’estero", "Valgerola, Valle dei Forni, Lecco, Schiara. Fab decide con voi prima del viaggio, in base all’obiettivo e all’esperienza del gruppo", f"costi condivisi e {FG}.", P),
            card("Fab e un compagno", "Trad di montagna a Snowdonia", "Agrippa sul Craig yr Ysfa. Chi altro viene arrampica con un istruttore ingaggiato", f"i tuoi costi e {FG}; la tariffa dell’istruttore la dividono quelli che arrampicano con lui.", P),
            card("Fab organizza", "Viaggi a piedi all’estero", "Karpathos del nord. Un International Mountain Leader si unisce se e quando il viaggio lo richiede", f"costi condivisi e {FG}, più la tariffa del leader se e quando si unisce.", P),
        ])
        + group("Guida una guida", "Quando l’obiettivo va oltre quello che possiamo fare da compagni, e sempre quando andiamo in cinque o più su terreno tecnico all’estero.", [
            card("Guida alpina locale, Fab assiste", "Scialpinismo, arrampicata e vie ferrate all’estero", "Un weekend più grande sulle Alpi, o un obiettivo più impegnativo", "la tariffa della guida divisa nel gruppo, costi condivisi, il 10% per l’organizzazione e £5 a testa al giorno per il Soccorso Alpino locale.", P),
        ])) + section("""<h2>Cosa c’è nel foglio costi</h2>
<p class="prose">Ogni viaggio organizzato ha un foglio costi prima che tu ti impegni.</p>""" + facts([
            ("Viaggio e alloggio", "Trasferimenti e alloggio, a prezzo di costo."),
            ("Guida o leader", "La tariffa piena, divisa nel gruppo."),
            ("Organizzazione", "10%, solo quando guida un professionista o nelle giornate in bici che Fab guida nel Regno Unito. Paga l’organizzazione, mai l’accompagnamento."),
            ("Field Guide", "Nei viaggi da compagni: un PDF scritto per quel viaggio, con percorso, tempi, mappe, logistica, dove dormire e le alternative se il tempo cambia. Ogni viaggio ha la sua, perché giornate, condizioni e programma cambiano ogni volta: chi viene la compra per ogni viaggio, anche in un posto dove siamo già stati. Chiunque altro può comprarla, e non prenota un posto. È così che si paga l’organizzazione. <a href=\"field-guides-it.html\">Field Guide &rarr;</a>"),
            ("Donazione", "£5 a persona al giorno: il Soccorso Alpino in Italia, una squadra di mountain rescue nel Regno Unito, o chi costruisce i sentieri nelle giornate in bici."),
        ])) + section("""
<div class="prose">
<h2>Dove vanno i soldi</h2>
<p>Il 10% per l’organizzazione e le Field Guide vanno a Fab Campaigns Ltd, che per ora gestisce Fab Rides. Finanziano la formazione di Fab: il Rock Climbing Instructor, l’International Mountain Leader, il Mountain Bike Leader Level 3 di British Cycling, il primo soccorso e l’assicurazione. Ogni giornata in cui Fab assiste una guida è una giornata in cui impara e la registra nel suo libretto.</p>
<h2>Perché chiediamo un contributo</h2>
<p>Per anni ho organizzato viaggi per gli amici a prezzo di costo, e spesso sotto. Un viaggio simile con una guida costa molte volte di più. Quella differenza non è giusta per le guide locali, che conoscono queste montagne meglio di chiunque. Non è giusta per gli amici che tornano a casa sentendosi in debito con me. Pagare bene la guida, mostrare ogni costo e rimettere una piccola parte in formazione e soccorso la rende giusta per tutti.</p>
<h2>Qualifiche</h2>
<p>Fab è Mountain Leader qualificato e Mountain Bike Leader Level 2 di British Cycling. Il Mountain Leader copre le giornate di cammino su colline e montagne del Regno Unito e dell’Irlanda, in condizioni estive. Ha fatto la formazione per il Mountain Bike Leader Level 3, e sta lavorando per il Rock Climbing Instructor e l’International Mountain Leader. Finché non li ottiene, tutto ciò che va oltre le sue qualifiche attuali lo guida un professionista qualificato.</p>
<p>Le giornate a pagamento partono quando assicurazione e iscrizioni 2027 sono confermate. Fino ad allora, tutto il <a href="2027-it.html">programma 2027</a> è una raccolta di manifestazioni di interesse.</p>
<h2>Restituire</h2>
<p>Se Fab Rides ti ha dato qualcosa e vuoi restituire, puoi contribuire al fondo per la formazione. Scrivici e ti spieghiamo come. Preferisci dare il tuo tempo? Aiuta a organizzare un viaggio, esplora un percorso, o porta un amico che lo amerà.</p>
<p>Prima di ogni uscita, leggi <a href="join-it.html">Partecipare</a> nella pagina Unisciti a noi.</p>
</div>""") + section(f"""
<div class="callout"><h3>Domande sui costi?</h3><p>Chiedi prima di impegnarti. Scrivi a <a href="mailto:{EMAIL}?subject={subject}"><code>{EMAIL}</code></a>.</p><div class="btn-row"><a class="btn" href="mailto:{EMAIL}?subject={subject}">Scrivici &rarr;</a><a class="btn ghost" href="2027-it.html">Il programma 2027</a></div></div>""")

    return (
        {"how-it-works.html": ("How Fab Rides Works | Fab Rides", "Free when we are local, shared and open when we travel: who leads, who pays, and where the money goes.", en)},
        {"how-it-works-it.html": ("Come funziona Fab Rides | Fab Rides", "Gratis vicino a casa, condiviso e trasparente quando viaggiamo: chi guida, chi paga, e dove vanno i soldi.", it)},
    )
