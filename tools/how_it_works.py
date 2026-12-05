"""How Fab Rides works: who leads, who pays and where the money goes, for every kind of day.
English and Italian. tools/build.py calls build(h) and adds both pages.
The draft-note box lists Fabrizio's open decisions; tools/check.py fails until it is removed."""

DRAFT_EN = """<div class="draft-note"><p class="eyebrow">Draft for Fab to review</p>
<p>Two decisions before this page goes live:</p>
<ul class="list">
<li>Mountain Leader days: publish &ldquo;from &pound;200 a day for the group, up to six, plus costs&rdquo; (recommended), or &ldquo;ask us&rdquo;?</li>
<li>Donations: a fixed &pound;5 per person per day, to mountain rescue on mountain days and to trail builders on bike days, instead of a percentage. Agreed?</li>
</ul></div>"""

DRAFT_IT = """<div class="draft-note"><p class="eyebrow">Bozza da rivedere per Fab</p>
<p>Due decisioni prima che questa pagina vada online:</p>
<ul class="list">
<li>Giornate da Mountain Leader: pubblichiamo &ldquo;da &pound;200 al giorno per il gruppo, fino a sei persone, pi&ugrave; i costi&rdquo; (consigliato), o &ldquo;chiedici&rdquo;?</li>
<li>Donazioni: &pound;5 fissi a persona al giorno, al soccorso in montagna nelle giornate in montagna e a chi costruisce i sentieri nelle giornate in bici, invece di una percentuale. D&rsquo;accordo?</li>
</ul></div>"""


def build(h):
    head, section, table, EMAIL = h.head, h.section, h.table, h.EMAIL
    subject = "Fab%20Rides%20costs"

    en = head("How Fab Rides Works", "Free when we&rsquo;re local. Shared and open when we travel. Who leads, who pays, and where the money goes.") \
        + section(DRAFT_EN) + section("""
<div class="prose">
<h2>The Short Version</h2>
<p>Most of what we do costs nothing: the Friday ride, an evening at the wall, a day at the crag with friends. When we travel further, or when a day needs a professional to lead it, there are real costs. We share them, we show them, and we pay the people who make the day possible.</p>
</div>""") + section("<h2>Kinds of Day</h2>" + table(["Kind of day", "Example", "Who leads", "What you pay"], [
        ["<strong>1. Local rides and sessions</strong>", "Friday MTB loop, evenings at Parthian", "We ride and climb together as friends", "Nothing, apart from your own wall entry"],
        ["<strong>2. Fab and one partner</strong>", "A climbing weekend in Lecco", "Nobody: two partners", "Your own costs"],
        ["<strong>3. Solo scouting</strong>", "Bergen, April 2027", "Fab, on his own", "Nothing: Fab pays his own way"],
        ["<strong>4. Mountain Leader days, UK</strong>", "Walking days and multi-day journeys, camping where it&rsquo;s legal", "Fab, as a qualified Mountain Leader", "A day rate for the group, which covers the planning, plus shared costs"],
        ["<strong>5. Mountain bike days further from home</strong>", "Day or weekend rides beyond our local loops", "Fab, as a British Cycling Level 2 Mountain Bike Leader", "Shared costs, the planning fee, and a donation to the people who build and maintain the trails"],
        ["<strong>6. Ski touring, climbing and via ferrata abroad, two to four of us</strong>", "Valgerola, Valle dei Forni, Lecco, Schiara", "Fab decides with you before the trip, by the objective and the group&rsquo;s experience. Beyond what we can do as peers, a local guida alpina leads and Fab assists", "As peers: shared costs only. With a guide: the guide&rsquo;s fee shared across the group, shared costs, the planning fee and a donation to the local mountain rescue"],
        ["<strong>7. Ski touring, climbing and via ferrata abroad, five or more</strong>", "A bigger weekend in the Alps", "Always a local guida alpina, with Fab assisting", "The guide&rsquo;s fee shared across the group, shared costs, the planning fee and a donation to the local mountain rescue"],
        ["<strong>8. Mountain trad in Snowdonia</strong>", "Agrippa on Craig yr Ysfa", "Fab climbs with one partner. Anyone else climbs with a hired instructor", "Your own costs; the instructor&rsquo;s fee shared by those who climb with them"],
        ["<strong>9. Walking trips abroad</strong>", "North Karpathos", "Fab hosts; an International Mountain Leader joins when the trip needs one", "Shared costs, plus the leader&rsquo;s fee when one joins"],
    ])) + section("""
<div class="prose">
<h2>What&rsquo;s on a Cost Sheet</h2>
<p>Every organised trip comes with a cost sheet before you commit. It shows:</p>
<ul class="list">
<li><strong>Travel and transfers.</strong></li>
<li><strong>Accommodation.</strong></li>
<li><strong>The guide&rsquo;s or leader&rsquo;s fee,</strong> at their full rate, split across the group.</li>
<li><strong>A 10% planning fee</strong> for the work of putting the trip together. It pays for planning, never for guiding. We charge it only when a professional leads, or on bike days Fab leads in the UK. When we go as peers, we share costs and nothing else.</li>
<li><strong>A small fixed donation</strong> per person to mountain rescue (the Soccorso Alpino in Italy, a mountain rescue team at home), or to the trail builders on bike days.</li>
</ul>
<h2>Where the Planning Fee Goes</h2>
<p>The planning fee is paid to Fab Campaigns Ltd, which runs Fab Rides for now. It goes into Fab&rsquo;s training: the Rock Climbing Instructor award, the International Mountain Leader, the British Cycling Level 3 Mountain Bike Leader, first aid and insurance. Every day Fab spends assisting a guide is a day he learns and logs.</p>
</div>""") + section("""
<div class="prose">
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

    it = head("Come funziona Fab Rides", "Gratis quando siamo vicino a casa. Condiviso e trasparente quando viaggiamo. Chi guida, chi paga, e dove vanno i soldi.") \
        + section(DRAFT_IT) + section("""
<div class="prose">
<h2>In breve</h2>
<p>Quasi tutto quello che facciamo non costa niente: il giro del venerdì, una serata in palestra, una giornata in falesia con gli amici. Quando andiamo più lontano, o quando una giornata richiede un professionista che la guidi, i costi ci sono. Li dividiamo, li mostriamo, e paghiamo le persone che rendono possibile la giornata.</p>
</div>""") + section("<h2>Tipi di giornata</h2>" + table(["Tipo di giornata", "Esempio", "Chi guida", "Cosa paghi"], [
        ["<strong>1. Uscite e sessioni vicino a casa</strong>", "Giro in MTB del venerdì, serate al Parthian", "Pedaliamo e arrampichiamo insieme da amici", "Niente, a parte il tuo ingresso in palestra"],
        ["<strong>2. Fab e un compagno</strong>", "Un weekend di arrampicata a Lecco", "Nessuno: due compagni di cordata", "I tuoi costi"],
        ["<strong>3. Esplorazione in solitaria</strong>", "Bergen, aprile 2027", "Fab, da solo", "Niente: Fab paga per sé"],
        ["<strong>4. Giornate da Mountain Leader, Regno Unito</strong>", "Giornate di cammino e traversate di più giorni, in tenda dove è permesso", "Fab, Mountain Leader qualificato", "Una tariffa giornaliera per il gruppo, che copre l’organizzazione, più i costi condivisi"],
        ["<strong>5. Mountain bike lontano da casa</strong>", "Giornate o weekend oltre i nostri giri abituali", "Fab, Mountain Bike Leader Level 2 di British Cycling", "Costi condivisi, il 10% per l’organizzazione, e una donazione a chi costruisce e cura i sentieri"],
        ["<strong>6. Scialpinismo, arrampicata e vie ferrate all’estero, da due a quattro</strong>", "Valgerola, Valle dei Forni, Lecco, Schiara", "Fab decide con voi prima del viaggio, in base all’obiettivo e all’esperienza del gruppo. Oltre quello che possiamo fare da compagni, guida una guida alpina locale e Fab fa da assistente", "Da compagni: solo i costi condivisi. Con una guida: la tariffa della guida divisa nel gruppo, costi condivisi, il 10% per l’organizzazione e una donazione al Soccorso Alpino locale"],
        ["<strong>7. Scialpinismo, arrampicata e vie ferrate all’estero, in cinque o più</strong>", "Un weekend più grande sulle Alpi", "Sempre una guida alpina locale, con Fab come assistente", "La tariffa della guida divisa nel gruppo, costi condivisi, il 10% per l’organizzazione e una donazione al Soccorso Alpino locale"],
        ["<strong>8. Trad di montagna a Snowdonia</strong>", "Agrippa sul Craig yr Ysfa", "Fab arrampica con un compagno. Chi altro viene arrampica con un istruttore ingaggiato", "I tuoi costi; la tariffa dell’istruttore divisa tra chi arrampica con lui"],
        ["<strong>9. Viaggi a piedi all’estero</strong>", "Karpathos del nord", "Fab organizza; un International Mountain Leader si unisce quando il viaggio lo richiede", "Costi condivisi, più la tariffa del leader quando c’è"],
    ])) + section("""
<div class="prose">
<h2>Cosa c’è nel foglio costi</h2>
<p>Ogni viaggio organizzato ha un foglio costi prima che tu ti impegni. Mostra:</p>
<ul class="list">
<li><strong>Viaggio e trasferimenti.</strong></li>
<li><strong>Alloggio.</strong></li>
<li><strong>La tariffa della guida o del leader,</strong> piena, divisa nel gruppo.</li>
<li><strong>Un 10% per l’organizzazione,</strong> per il lavoro di mettere insieme il viaggio. Paga l’organizzazione, mai l’accompagnamento. Lo chiediamo solo quando guida un professionista, o nelle giornate in bici che Fab guida nel Regno Unito. Quando andiamo da compagni, dividiamo i costi e basta.</li>
<li><strong>Una piccola donazione fissa</strong> a persona al soccorso in montagna (il Soccorso Alpino in Italia, una squadra di mountain rescue nel Regno Unito), o a chi costruisce i sentieri nelle giornate in bici.</li>
</ul>
<h2>Dove va il 10% per l’organizzazione</h2>
<p>Il 10% va a Fab Campaigns Ltd, che per ora gestisce Fab Rides. Finanzia la formazione di Fab: il Rock Climbing Instructor, l’International Mountain Leader, il Mountain Bike Leader Level 3 di British Cycling, il primo soccorso e l’assicurazione. Ogni giornata in cui Fab assiste una guida è una giornata in cui impara e la registra nel suo libretto.</p>
</div>""") + section("""
<div class="prose">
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
