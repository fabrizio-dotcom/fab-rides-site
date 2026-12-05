"""2027 group long weekends: one page per trip, English and Italian. tools/build.py calls build(h).
Months only, no dates yet. Each page ends with an expression-of-interest email (no forms)."""

SKI_RULES_EN = """<ul class="list">
<li><strong>For confident intermediate ski tourers</strong> with their own full kit. Not for beginners.</li>
<li><strong>Avalanche kit for everyone:</strong> transceiver, probe, shovel and skins, and you know how to use them. We practise searches together.</li>
<li><strong>We read the avalanche bulletin every day</strong> and choose the route by it.</li>
<li><strong>We aren&rsquo;t mountain guides.</strong> Before each trip, Fab decides with the group whether a local guida alpina leads, by the objective and our experience; with five or more, one always does. When a guide comes, Fab assists and we share the guide&rsquo;s fee openly. When we go as peers, you decide whether the tour, the snow and the terrain are right for you, and you can turn back at any time. <a href="how-it-works.html">Who leads and who pays &rarr;</a></li>
<li><strong>Insurance</strong> that covers ski touring and mountain rescue abroad.</li>
</ul>
<p><a href="place-valtellina-ski-touring.html">How we ski tour &rarr;</a></p>"""

SKI_RULES_IT = """<ul class="list">
<li><strong>Per scialpinisti di livello intermedio sicuri</strong>, con la loro attrezzatura completa. Non per principianti.</li>
<li><strong>Kit di autosoccorso per tutti:</strong> ARTVA, sonda, pala e pelli, e saperli usare. Ci esercitiamo insieme nella ricerca.</li>
<li><strong>Leggiamo il bollettino valanghe ogni giorno</strong> e scegliamo il percorso di conseguenza.</li>
<li><strong>Non siamo guide alpine.</strong> Prima di ogni viaggio, Fab decide con il gruppo se serve una guida alpina locale, in base all&rsquo;obiettivo e alla nostra esperienza; in cinque o pi&ugrave;, c&rsquo;&egrave; sempre. Quando c&rsquo;&egrave; una guida, Fab fa da assistente e la tariffa la dividiamo in modo trasparente. Quando andiamo da compagni, decidi tu se la gita, la neve e il terreno fanno per te, e puoi tornare indietro in qualsiasi momento. <a href="how-it-works-it.html">Chi guida e chi paga &rarr;</a></li>
<li><strong>Assicurazione</strong> che copra lo scialpinismo e il soccorso in montagna all&rsquo;estero.</li>
</ul>
<p><a href="place-valtellina-ski-touring-it.html">Come facciamo scialpinismo &rarr;</a></p>"""

CLIMB_RULES_EN = """<ul class="list">
<li><strong>Helmets are mandatory</strong> on our outdoor days.</li>
<li>Bring your own <strong>harness, helmet and shoes</strong>; tell us what other gear you have and we share the rest.</li>
<li><strong>Our days are informal.</strong> We climb together as friends and share what we know; none of it is professional instruction. On trips abroad, a local guide leads when the objective needs one, and always with five or more; we share the fee openly.</li>
<li><strong>Insurance</strong> that covers climbing, and mountain rescue when we&rsquo;re abroad.</li>
</ul>"""

CLIMB_RULES_IT = """<ul class="list">
<li><strong>Il casco &egrave; obbligatorio</strong> nelle nostre giornate all&rsquo;aperto.</li>
<li>Porta <strong>imbrago, casco e scarpette</strong> tuoi; dicci che altro materiale hai e il resto lo condividiamo.</li>
<li><strong>Le nostre giornate sono informali.</strong> Arrampichiamo insieme da amici e condividiamo quello che sappiamo; niente di tutto questo &egrave; insegnamento professionale. Nei viaggi all&rsquo;estero guida una guida locale quando l&rsquo;obiettivo lo richiede, e sempre in cinque o pi&ugrave;; la tariffa la dividiamo in modo trasparente.</li>
<li><strong>Assicurazione</strong> che copra l&rsquo;arrampicata, e il soccorso in montagna quando siamo all&rsquo;estero.</li>
</ul>"""


def build(h):
    trip_head, section, EMAIL = h.trip_head, h.section, h.EMAIL

    def interest(subject, lang):
        s = subject.replace(" ", "%20")
        if lang == "it":
            return section(f"""
<div class="callout" id="interest">
<h2>Manifesta il tuo interesse</h2>
<p>Scrivi a <a href="mailto:{EMAIL}?subject={s}"><code>{EMAIL}</code></a> con &ldquo;{subject}&rdquo; nell&rsquo;oggetto: dicci la tua esperienza e cosa ti piacerebbe fare. Le date si fissano quando il gruppo prende forma. Costi condivisi e Field Guide del viaggio li vedi prima di impegnarti. <a href="how-it-works-it.html">Chi guida e chi paga &rarr;</a></p>
<div class="btn-row"><a class="btn" href="mailto:{EMAIL}?subject={s}">Manifesta interesse &rarr;</a><a class="btn ghost" href="2027-it.html">Tutto il programma 2027</a></div>
</div>""")
        return section(f"""
<div class="callout" id="interest">
<h2>Express Your Interest</h2>
<p>Email <a href="mailto:{EMAIL}?subject={s}"><code>{EMAIL}</code></a> with &ldquo;{subject}&rdquo; in the subject: tell us your experience and what you&rsquo;d like to do. Dates are set once the group takes shape. Shared costs and the trip&rsquo;s Field Guide are shown before you commit. <a href="how-it-works.html">Who leads and who pays &rarr;</a></p>
<div class="btn-row"><a class="btn" href="mailto:{EMAIL}?subject={s}">Express Interest &rarr;</a><a class="btn ghost" href="2027.html">The full 2027 programme</a></div>
</div>""")

    en, it = {}, {}

    # ---------------- February: Valgerola ----------------
    en["trip-valgerola-2027.html"] = ("Valgerola, February 2027 | Fab Rides", "Ski touring in Valgerola in early February 2027: a group long weekend from our base in Sacco.",
        trip_head("2027.html", "2027", "Valgerola", "February: a long weekend of ski touring in deep winter, from our base in Sacco.") + section("""
<div class="prose">
<h2>The Plan</h2>
<p>A long weekend in the first part of February, ski touring in Valgerola from Fab&rsquo;s base in Sacco. Away from the big resorts, the side valleys of the Orobie are wide open in winter. We skin up through larch and pasture, enjoy the quiet at the top and choose our line down.</p>
<p>If the snow is better next door, we move: Val Tartano is close by.</p>
<h2 data-gap>Who It&rsquo;s For</h2>
""" + SKI_RULES_EN + """
<h2 data-gap>Getting There and Staying</h2>
<ul class="list">
<li><strong>Getting there:</strong> fly to Milan or Bergamo, then about two hours by car. We share cars from the airport.</li>
<li><strong>Staying:</strong> close to Sacco. We usually suggest the Agriturismo Ortesida near Morbegno; <a href="place-valtellina.html">more on Valtellina</a>.</li>
</ul>
</div>""") + interest("Valgerola 2027", "en"))
    it["trip-valgerola-2027-it.html"] = ("Valgerola, febbraio 2027 | Fab Rides", "Scialpinismo in Valgerola a inizio febbraio 2027: un weekend lungo di gruppo dalla nostra base a Sacco.",
        trip_head("2027-it.html", "2027", "Valgerola", "Febbraio: un weekend lungo di scialpinismo in pieno inverno, dalla nostra base a Sacco.") + section("""
<div class="prose">
<h2>Il programma</h2>
<p>Un weekend lungo nella prima parte di febbraio, con lo scialpinismo in Valgerola dalla base di Fab a Sacco. Lontano dai grandi comprensori, le valli laterali delle Orobie d&rsquo;inverno sono spazi aperti. Saliamo con le pelli tra larici e pascoli, ci godiamo il silenzio in cima e scegliamo la nostra linea in discesa.</p>
<p>Se la neve &egrave; migliore nella valle accanto, ci spostiamo: la Val Tartano &egrave; vicina.</p>
<h2 data-gap>Per chi</h2>
""" + SKI_RULES_IT + """
<h2 data-gap>Come arrivare e dove dormire</h2>
<ul class="list">
<li><strong>Come arrivare:</strong> volo su Milano o Bergamo, poi circa due ore in auto. Dall&rsquo;aeroporto condividiamo le macchine.</li>
<li><strong>Dove dormire:</strong> vicino a Sacco. Di solito consigliamo l&rsquo;Agriturismo Ortesida, vicino a Morbegno; <a href="place-valtellina-it.html">di pi&ugrave; sulla Valtellina</a>.</li>
</ul>
</div>""") + interest("Valgerola 2027", "it"))

    # ---------------- March: skis and rock ----------------
    en["trip-skis-and-rock-2027.html"] = ("Skis and Rock, March 2027 | Fab Rides", "March 2027: ski touring in the Bergamasque Alps or Valle Spluga, and limestone climbing in Lecco. A group long weekend.",
        trip_head("2027.html", "2027", "Skis and Rock", "March: ski touring in the Bergamasque Alps or Valle Spluga, and limestone in Lecco. One long weekend, two kinds of day.") + section("""
<div class="prose">
<h2>The Plan</h2>
<p>In March the days get longer and the snow settles. We tour in the Bergamasque Alps, or go higher to Valle Spluga and the Maloja Pass if the season is thin.</p>
<p>Then we swap skis for rock in Lecco, a climbing town with a long history. In the cool months our crags there are Galbiate and Piani d&rsquo;Erna. Come for the touring, the climbing, or both.</p>
<h2 data-gap>Ski Touring Days</h2>
""" + SKI_RULES_EN + """
<h2 data-gap>Climbing Days</h2>
""" + CLIMB_RULES_EN + """
<p><a href="place-lake-como.html">More on Lake Como and Lecco &rarr;</a></p>
<h2 data-gap>Getting There</h2>
<p>Fly to Milan or Bergamo. Lecco is about an hour from Milan; the touring is within driving distance.</p>
</div>""") + interest("Skis and Rock 2027", "en"))
    it["trip-skis-and-rock-2027-it.html"] = ("Sci e roccia, marzo 2027 | Fab Rides", "Marzo 2027: scialpinismo sulle Orobie bergamasche o in Valle Spluga, e arrampicata su calcare a Lecco. Un weekend lungo di gruppo.",
        trip_head("2027-it.html", "2027", "Sci e roccia", "Marzo: scialpinismo sulle Orobie bergamasche o in Valle Spluga, e calcare a Lecco. Un weekend lungo, due tipi di giornata.") + section("""
<div class="prose">
<h2>Il programma</h2>
<p>A marzo le giornate si allungano e la neve si assesta. Facciamo scialpinismo sulle Orobie bergamasche, oppure saliamo in Valle Spluga e al Passo del Maloja se la stagione &egrave; magra.</p>
<p>Poi cambiamo gli sci con la roccia a Lecco, citt&agrave; di arrampicatori con una lunga tradizione. Nei mesi freschi le nostre falesie l&igrave; sono Galbiate e i Piani d&rsquo;Erna. Vieni per lo scialpinismo, per l&rsquo;arrampicata, o per entrambi.</p>
<h2 data-gap>Le giornate di scialpinismo</h2>
""" + SKI_RULES_IT + """
<h2 data-gap>Le giornate di arrampicata</h2>
""" + CLIMB_RULES_IT + """
<p><a href="place-lake-como-it.html">Di pi&ugrave; sul Lago di Como e Lecco &rarr;</a></p>
<h2 data-gap>Come arrivare</h2>
<p>Volo su Milano o Bergamo. Lecco &egrave; a circa un&rsquo;ora da Milano; lo scialpinismo &egrave; a portata d&rsquo;auto.</p>
</div>""") + interest("Sci e roccia 2027", "it"))

    # ---------------- May: Valle dei Forni ----------------
    en["trip-forni-2027.html"] = ("Valle dei Forni, May 2027 | Fab Rides", "May 2027: late-season ski touring in the Valle dei Forni above Santa Caterina, and rock lower down. A group long weekend.",
        trip_head("2027.html", "2027", "Valle dei Forni", "May: late-season ski touring towards the glaciers of the Ortles-Cevedale, and rock lower down in the valley.") + section("""
<div class="prose">
<h2>The Plan</h2>
<p>Above Santa Caterina the road ends and the Valle dei Forni opens towards the glaciers of the Ortles-Cevedale, in the Stelvio National Park. It holds some of the best ski touring in Europe, and in May the high ground still carries snow.</p>
<p>We start early, ski while the snow is firm and are down by lunch. Afternoons are for rock lower down in Valtellina, or for rest.</p>
<h2 data-gap>Who It&rsquo;s For</h2>
""" + SKI_RULES_EN + """
<p>High glacier terrain asks for more than a valley tour. We agree routes, extra kit and whether we bring a guide with the group before we go.</p>
<h2 data-gap>Climbing in the Afternoons</h2>
""" + CLIMB_RULES_EN + """
<p><a href="place-valle-dei-forni.html">More on the Valle dei Forni &rarr;</a></p>
</div>""") + interest("Valle dei Forni 2027", "en"))
    it["trip-forni-2027-it.html"] = ("Valle dei Forni, maggio 2027 | Fab Rides", "Maggio 2027: scialpinismo di fine stagione in Valle dei Forni sopra Santa Caterina, e roccia pi&ugrave; in basso. Un weekend lungo di gruppo.",
        trip_head("2027-it.html", "2027", "Valle dei Forni", "Maggio: scialpinismo di fine stagione verso i ghiacciai dell&rsquo;Ortles-Cevedale, e roccia pi&ugrave; in basso nella valle.") + section("""
<div class="prose">
<h2>Il programma</h2>
<p>Sopra Santa Caterina finisce la strada e la Valle dei Forni si apre verso i ghiacciai dell&rsquo;Ortles-Cevedale, nel Parco Nazionale dello Stelvio. Qui c&rsquo;&egrave; parte del miglior scialpinismo d&rsquo;Europa, e a maggio in quota la neve resiste ancora.</p>
<p>Partiamo presto, sciamo finch&eacute; la neve &egrave; dura e siamo gi&ugrave; per pranzo. I pomeriggi sono per la roccia pi&ugrave; in basso in Valtellina, o per riposare.</p>
<h2 data-gap>Per chi</h2>
""" + SKI_RULES_IT + """
<p>Il terreno glaciale in quota chiede pi&ugrave; di una gita in valle. Prima di partire decidiamo insieme percorsi, attrezzatura in pi&ugrave; e se portare una guida con il gruppo.</p>
<h2 data-gap>Arrampicata il pomeriggio</h2>
""" + CLIMB_RULES_IT + """
<p><a href="place-valle-dei-forni-it.html">Di pi&ugrave; sulla Valle dei Forni &rarr;</a></p>
</div>""") + interest("Valle dei Forni 2027", "it"))

    # ---------------- June: Sicily ----------------
    en["trip-sicily-2027.html"] = ("Sicily, June 2027 | Fab Rides", "June 2027: a group long weekend of sport climbing on Sicilian limestone.",
        trip_head("2027.html", "2027", "Sicily", "June: a long weekend of sport climbing on Sicilian limestone.") + section("""
<div class="prose">
<h2>The Plan</h2>
<p>A long weekend of sport climbing in Sicily in June. The exact area is still to be chosen, and we&rsquo;ll share it here with flights and base.</p>
<p>June in Sicily is warm. We climb in the shade, start early and finish late, and keep the hottest hours for a long lunch.</p>
<h2 data-gap>Who It&rsquo;s For</h2>
<p>Sport climbers who lead or second with confidence. Tell us your grades and we&rsquo;ll pick sectors that suit the group.</p>
""" + CLIMB_RULES_EN + """
</div>""") + interest("Sicily 2027", "en"))
    it["trip-sicily-2027-it.html"] = ("Sicilia, giugno 2027 | Fab Rides", "Giugno 2027: un weekend lungo di gruppo di arrampicata sportiva sul calcare siciliano.",
        trip_head("2027-it.html", "2027", "Sicilia", "Giugno: un weekend lungo di arrampicata sportiva sul calcare siciliano.") + section("""
<div class="prose">
<h2>Il programma</h2>
<p>Un weekend lungo di arrampicata sportiva in Sicilia a giugno. La zona precisa &egrave; ancora da scegliere: la condivideremo qui con voli e base.</p>
<p>A giugno in Sicilia fa caldo. Arrampichiamo all&rsquo;ombra, partiamo presto e finiamo tardi, e teniamo le ore pi&ugrave; calde per un pranzo lungo.</p>
<h2 data-gap>Per chi</h2>
<p>Arrampicatori sportivi che vanno da primi o da secondi con sicurezza. Dicci i tuoi gradi e sceglieremo settori adatti al gruppo.</p>
""" + CLIMB_RULES_IT + """
</div>""") + interest("Sicilia 2027", "it"))

    # ---------------- June (and maybe September): Snowdonia ----------------
    en["trip-snowdonia-2027.html"] = ("Snowdonia, June 2027 | Fab Rides", "June 2027, and perhaps September: a group long weekend of trad climbing in Snowdonia (Eryri), North Wales.",
        trip_head("2027.html", "2027", "Snowdonia", "June, and perhaps again in September: a long weekend of classic mountain trad on Craig yr Ysfa, in the Carneddau.") + section("""
<div class="prose">
<h2>The Plan</h2>
<p>A long weekend of trad climbing in Snowdonia (Eryri) in June, when the days are longest and the mountain crags are often at their driest. If it works, we go back in September, when the school holidays are over and the valleys are quieter.</p>
<p>Our main objective is Craig yr Ysfa, a big mountain crag on the east face of Carnedd Llywelyn, in the quiet Carneddau. It faces south-east, keeps the sun from dawn until late afternoon and has little seepage after rain. Agrippa is the route that brings me here.</p>
<h3>Objectives on Craig yr Ysfa</h3>
<ul class="list">
<li><strong>Agrippa (E1 5a):</strong> the reason we&rsquo;re going. Four pitches of 5a, about 113 metres, up to the Bilberry Ledge. It asks for technique and a steady head, and the rock can be lichenous.</li>
<li><strong>Amphitheatre Buttress (VD ***):</strong> nearly 300 metres of ridge, a contender for the best Very Difficult in the UK.</li>
<li><strong>Great Gully (S ***):</strong> the chimney line first climbed in 1900.</li>
<li><strong>Pinnacle Wall (S 4a ***):</strong> the classic upper wall.</li>
<li><strong>Mur y Niwl and The Grimmet (VS):</strong> two of the best mountain VSs in Wales, quite different from each other.</li>
<li><strong>Aura (E2):</strong> for the strongest leaders in the group.</li>
</ul>
<p>The walk in from Cwm Eigiau takes well over an hour, and the routes on the Mur y Niwl wall are reached by abseil. On other days, the Llanberis Pass and its classics are close by.</p>
<p>North Wales rain is a great leveller. The plan stays flexible and follows the weather.</p>
<h2 data-gap>Who It&rsquo;s For</h2>
<p>Trad climbers who lead or second with confidence. If you lead, tell us what rack you have.</p>
""" + CLIMB_RULES_EN + """
<h2 data-gap>Getting There</h2>
<p>It&rsquo;s a long drive from Winchester, so we share cars and leave on Friday.</p>
</div>""") + interest("Snowdonia 2027", "en"))
    it["trip-snowdonia-2027-it.html"] = ("Snowdonia, giugno 2027 | Fab Rides", "Giugno 2027, e forse settembre: un weekend lungo di gruppo di arrampicata trad in Snowdonia (Eryri), Galles del Nord.",
        trip_head("2027-it.html", "2027", "Snowdonia", "Giugno, e forse di nuovo a settembre: un weekend lungo di trad classico di montagna su Craig yr Ysfa, nei Carneddau.") + section("""
<div class="prose">
<h2>Il programma</h2>
<p>Un weekend lungo di arrampicata trad in Snowdonia (Eryri) a giugno, quando le giornate sono le pi&ugrave; lunghe e le pareti di montagna sono spesso al loro meglio. Se funziona, ci torniamo a settembre, quando le vacanze scolastiche sono finite e le valli sono pi&ugrave; tranquille.</p>
<p>Il nostro obiettivo principale &egrave; Craig yr Ysfa, una grande parete di montagna sul versante est del Carnedd Llywelyn, nei tranquilli Carneddau. &Egrave; esposta a sud-est, prende il sole dall&rsquo;alba al tardo pomeriggio e dopo la pioggia resta poco bagnata. Agrippa &egrave; la via che mi porta qui.</p>
<h3>Obiettivi su Craig yr Ysfa</h3>
<ul class="list">
<li><strong>Agrippa (E1 5a):</strong> il motivo per cui andiamo. Quattro tiri di 5a, circa 113 metri, fino al Bilberry Ledge. Chiede tecnica e sangue freddo, e la roccia pu&ograve; essere coperta di licheni.</li>
<li><strong>Amphitheatre Buttress (VD ***):</strong> quasi 300 metri di cresta, candidata a miglior Very Difficult del Regno Unito.</li>
<li><strong>Great Gully (S ***):</strong> la linea di camini salita per la prima volta nel 1900.</li>
<li><strong>Pinnacle Wall (S 4a ***):</strong> la classica della parete superiore.</li>
<li><strong>Mur y Niwl e The Grimmet (VS):</strong> due delle pi&ugrave; belle VS di montagna del Galles, molto diverse tra loro.</li>
<li><strong>Aura (E2):</strong> per i primi di cordata pi&ugrave; forti del gruppo.</li>
</ul>
<p>L&rsquo;avvicinamento da Cwm Eigiau richiede ben pi&ugrave; di un&rsquo;ora, e alle vie della parete del Mur y Niwl si arriva in corda doppia. Negli altri giorni, il Llanberis Pass e le sue classiche sono vicini.</p>
<p>La pioggia del Galles del Nord mette tutti d&rsquo;accordo. Il programma resta flessibile e segue il meteo.</p>
<h2 data-gap>Per chi</h2>
<p>Arrampicatori trad che vanno da primi o da secondi con sicurezza. Se vai da primo, dicci che materiale da protezione hai.</p>
""" + CLIMB_RULES_IT + """
<h2 data-gap>Come arrivare</h2>
<p>Da Winchester &egrave; un lungo viaggio in auto: condividiamo le macchine e partiamo il venerd&igrave;.</p>
</div>""") + interest("Snowdonia 2027", "it"))

    # ---------------- July: Schiara ----------------
    en["trip-schiara-2027.html"] = ("Schiara, July 2027 | Fab Rides", "July 2027: via ferratas and nights out on the Schiara above Belluno, in the Dolomiti Bellunesi National Park. A group long weekend.",
        trip_head("2027.html", "2027", "Schiara", "July: via ferratas and nights out on the Schiara above Belluno, before Greece.") + section("""
<div class="prose">
<h2>The Plan</h2>
<p>The Schiara rises straight above Belluno, in the Dolomiti Bellunesi National Park. I spent days here in 2026, on its ferratas and in wild camps. In July we go together.</p>
<p>We walk up from Case Bortot to the Rifugio 7&deg; Alpini, under the south face, and use it as our base. From there: the Ferrata Zacchi, the Ferrata Berti over the summit, and the Ferrata Piero Rossi (once called Marmol) back down. The hut is open from mid-June to the end of September.</p>
<h2 data-gap>Who It&rsquo;s For</h2>
<ul class="list">
<li><strong>Via ferrata experience</strong> and a head for heights. The Zacchi is graded difficult.</li>
<li><strong>Your own kit:</strong> harness, via ferrata lanyard with energy absorber, helmet and gloves.</li>
<li><strong>Long days:</strong> big height gain, and we aim to be off exposed ground by early afternoon, when storms tend to build.</li>
<li><strong>Insurance</strong> that covers via ferrata and mountain rescue abroad.</li>
</ul>
<p>Our days are informal: we go as friends, and none of it is guiding or instruction.</p>
<p><a href="place-dolomites.html">More on the Dolomites &rarr;</a></p>
</div>""") + interest("Schiara 2027", "en"))
    it["trip-schiara-2027-it.html"] = ("Schiara, luglio 2027 | Fab Rides", "Luglio 2027: vie ferrate e notti fuori sulla Schiara sopra Belluno, nel Parco Nazionale Dolomiti Bellunesi. Un weekend lungo di gruppo.",
        trip_head("2027-it.html", "2027", "Schiara", "Luglio: vie ferrate e notti fuori sulla Schiara sopra Belluno, prima della Grecia.") + section("""
<div class="prose">
<h2>Il programma</h2>
<p>La Schiara si alza dritta sopra Belluno, nel Parco Nazionale Dolomiti Bellunesi. Nel 2026 ci ho passato diversi giorni, sulle sue ferrate e in bivacco. A luglio ci andiamo insieme.</p>
<p>Saliamo da Case Bortot al Rifugio 7&deg; Alpini, sotto la parete sud, e lo usiamo come base. Da l&igrave;: la Ferrata Zacchi, la Ferrata Berti fino in cima, e la Ferrata Piero Rossi (ex Marmol) per scendere. Il rifugio &egrave; aperto da met&agrave; giugno a fine settembre.</p>
<h2 data-gap>Per chi</h2>
<ul class="list">
<li><strong>Esperienza di vie ferrate</strong> e assenza di vertigini. La Zacchi &egrave; classificata difficile.</li>
<li><strong>Attrezzatura tua:</strong> imbrago, set da ferrata con dissipatore, casco e guanti.</li>
<li><strong>Giornate lunghe:</strong> molto dislivello, e cerchiamo di essere fuori dai tratti esposti dal primo pomeriggio, quando tendono a formarsi i temporali.</li>
<li><strong>Assicurazione</strong> che copra le vie ferrate e il soccorso in montagna all&rsquo;estero.</li>
</ul>
<p>Le nostre giornate sono informali: andiamo da amici, e niente di tutto questo &egrave; accompagnamento o insegnamento.</p>
<p><a href="place-dolomites-it.html">Di pi&ugrave; sulle Dolomiti &rarr;</a></p>
</div>""") + interest("Schiara 2027", "it"))

    return en, it
