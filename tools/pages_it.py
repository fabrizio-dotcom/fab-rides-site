"""Italian version of the main pages. tools/build.py calls build(h), where h holds the shared helpers.
The English pages are the main version: when an English page changes, update its Italian twin here too."""


def build(h):
    head, section, places, table = h.head, h.section, h.places, h.table
    winter_notice, rhythm_note = h.winter_notice, h.rhythm_note
    FFFN, EMAIL = h.FFFN, h.EMAIL

    # ---------------- Home ----------------
    home = f"""
<div class="hero">
  <img src="{h.HERO}" srcset="{h.HERO_SRCSET}" sizes="100vw" width="1920" height="1081" alt="Tre rider scendono lungo una cresta erbosa sotto le Pale di San Martino, Dolomiti" fetchpriority="high">
  <div class="wrap">
<div class="hero-copy">
    <h1>Pedaliamo. Arrampichiamo. Esploriamo.</h1>
    <p>Una comunit&agrave; di appassionati di outdoor, dai sentieri dell&rsquo;Hampshire alle creste delle Dolomiti, che costruisce relazioni vere attraverso l&rsquo;avventura condivisa.</p>
    <div class="btn-row"><a class="btn" href="join-it.html">Unisciti alla comunit&agrave; &rarr;</a></div>
  </div>
</div>
</div>
""" + winter_notice("join-it.html#contact") + section("""
<h2>Tre modi per esserci</h2>
<div class="grid">
  <div class="card place"><span class="tag">Gratis</span><h3>Vieni con noi</h3><p>Giri del venerd&igrave;, serate in palestra, giornate in falesia. Vicino a casa e aperti a tutti.</p><a class="more" href="join-it.html">Unisciti a noi &rarr;</a></div>
  <div class="card place"><span class="tag">2027</span><h3>Viaggia con noi</h3><p>Weekend lunghi sulle Alpi e nel Regno Unito, e una settimana a Karpathos. Su invito, con i costi in chiaro prima di impegnarti.</p><a class="more" href="2027-it.html">Il programma &rarr;</a></div>
  <div class="card place"><span class="tag">Da solo</span><h3>Vai per conto tuo</h3><p>Le nostre Field Guide: i percorsi, le persone e le storie di ogni posto, messi per iscritto per usarli quando ti va.</p><a class="more" href="field-guides-it.html">Field Guide &rarr;</a></div>
</div>""") + section("""
<div class="prose">
<h2>In cosa crediamo</h2>
<p>Le intuizioni pi&ugrave; profonde arrivano in movimento. Non nelle sale riunioni. Non davanti a uno schermo. Arrivano dalla realt&agrave; fisica della fatica condivisa: macinare una salita insieme, fare sicura a qualcuno nel passo chiave, leggere la montagna prima che cambi il tempo.</p>
<p>Fab Rides non &egrave; un club, e non serve a fare soldi. Qui non ci sono clienti, solo compagni d&rsquo;avventura. Quello che ci scambiamo &egrave; tempo, fatica e storie. <em>Pochi ma buoni.</em></p>
<blockquote>La vera avventura ti porta fuori dalla tua zona di comfort, senza sapere come andr&agrave; a finire.</blockquote>
<p><a href="san-fanurio-it.html">San Fanurio, il santo di ci&ograve; che si ritrova, e perch&eacute; lo teniamo vicino &rarr;</a></p>
</div>""") + section("""
<h2>Cosa facciamo</h2>
<div class="grid">
  <div class="card"><h3>Bici</h3><p>Mountain bike tra Hampshire, Surrey Hills e Dolomiti. Prima la compagnia, poi la prestazione.</p><a class="more" href="ride-it.html">Scopri &rarr;</a></div>
  <div class="card"><h3>Arrampicata</h3><p>Pareti indoor e falesie all&rsquo;aperto, da Swanage alle Alpi. Tutti i livelli, niente ego.</p><a class="more" href="climb-it.html">Scopri &rarr;</a></div>
  <div class="card"><h3>Sci</h3><p>Avventure invernali in Valtellina e sulle Alpi. Piste, scialpinismo, linee fresche.</p><a class="more" href="ski-it.html">Scopri &rarr;</a></div>
  <div class="card"><h3>Cammino, escursioni, corsa</h3><p>Giornate in montagna a piedi con Fab come Mountain Leader nel nord di Snowdonia, nei Brecon Beacons, nei Cairngorms e nel Lake District. Escursioni estive in Valtellina, trail running, e una settimana sui sentieri del nord di Karpathos.</p><a class="more" href="2027-it.html#walking">Scopri &rarr;</a></div>
</div>""") + section("<h2>Il nostro ritmo</h2>" + rhythm_note() + table(["Quando", "Cosa", "Per chi"], [
        ["<strong>Luned&igrave;, mercoled&igrave; e venerd&igrave; sera</strong>", "Arrampicata indoor al Parthian di Southampton", "Tutti i livelli"],
        ["<strong>Venerd&igrave; mattina</strong>", "Giro locale in MTB", "Habitu&eacute;, orari flessibili"],
        ["<strong>Sabato</strong>", "Uscita principale della comunit&agrave;: Surrey Hills, QECP, giornate fuori porta", "Aperta a tutti"],
        ["<strong>Domenica mattina</strong>", "Giri per famiglie, ritmo pi&ugrave; tranquillo, caff&egrave; dopo il giro", "Famiglie, chi ha iniziato da poco"],
        ["<strong>Viaggi stagionali</strong>", "Valtellina (da Pasqua a ottobre), Dolomiti (da maggio a luglio), scialpinismo (febbraio, marzo e maggio nel 2027), e pi&ugrave; lontano", "Su manifestazione di interesse"],
    ]) + """
<p data-gap>Niente sistemi di prenotazione. Solo un invito a unirti a noi.</p>
<p>Per ora Fab Rides opera sotto Fab Campaigns Ltd. Stiamo decidendo se restare cos&igrave; o dare a Fab Rides una struttura sua, e condivideremo qui la decisione.</p>
<p><a href="how-it-works-it.html">Come funziona Fab Rides: chi guida e chi paga &rarr;</a></p>
<div class="btn-row"><a class="btn ghost" href="where-we-gather-it.html">Guarda dove ci ritroviamo &rarr;</a><a class="btn" href="join-it.html">Unisciti alla comunit&agrave; &rarr;</a></div>""") + section(f"""
<div class="prose">
<h2>Fab Riders</h2>
<p>Fab Riders &egrave; il nome di tutti noi: amici nuovi e di vecchia data che condividono questo modo di fare. La comunit&agrave; ci ha portato dai sentieri dell&rsquo;Hampshire a una gara a tappe in Sudafrica, fino alle vie lunghe in Dolomiti.</p>
<p>Le avventure finiscono dritte nella scrittura. Ogni venerd&igrave;, le esperienze delle nostre uscite, falesie e montagne trovano spazio nelle <strong>Fab&rsquo;s Friday Field Notes</strong> (in inglese).</p>
<div class="btn-row"><a class="btn ghost" href="{FFFN}">Leggi le Fab&rsquo;s Friday Field Notes &rarr;</a></div>
</div>""")

    # ---------------- Ride ----------------
    ride = head("Bici", "Mountain bike in compagnia. Niente ego. Nessuno resta indietro. Solo bei sentieri e compagnia migliore.") + section("""
<div class="prose">
<h2>Come pedaliamo</h2>
<p>Ogni uscita &egrave; prima di tutto compagnia, poi prestazione. Aspettiamo agli incroci. Ci raggruppiamo in salita. Ci fermiamo per le foto, per due chiacchiere, per il panorama. Lo scopo non &egrave; battere un segmento. &Egrave; vivere un&rsquo;esperienza insieme.</p>
<p>Questo non vuol dire che non ci spingiamo. Alcune uscite sono tecniche. Alcune sono lunghe. Alcune hanno salite e discese vere che metteranno alla prova la tua guida. Ma nessuno resta indietro, e nessuno si sente un peso per il gruppo.</p>
<p>Fab &egrave; Mountain Bike Leader Level 2 di British Cycling. I giri vicino a casa restano gratuiti e informali. Le giornate pi&ugrave; lunghe lontano da casa le guida Fab, con i costi in chiaro. <a href="how-it-works-it.html">Come funziona &rarr;</a></p>
<h3>Cosa aspettarsi</h3>
<ul class="list">
<li><strong>Ritmo:</strong> da conversazione. Se non riusciamo a parlare, stiamo andando troppo forte.</li>
<li><strong>Durata:</strong> 2&ndash;4 ore. Sempre comunicata in anticipo.</li>
<li><strong>Terreno:</strong> un mix di singletrack, bridleway e qualche tratto di strada.</li>
<li><strong>Livello:</strong> tutti i livelli sono benvenuti. Prima volta? Faccelo sapere.</li>
<li><strong>Dopo il giro:</strong> sosta al pub o al bar. Met&agrave; delle relazioni si costruisce dopo il giro.</li>
</ul>
</div>""") + section("<h2>Dove pedaliamo</h2>" + places([
        ("Queen Elizabeth Country Park", "Base locale", "I nostri sentieri di casa. Flow trail, pump track, vere discese enduro. A 40 minuti da Winchester, la scelta fissa per il venerd&igrave; mattina e la domenica."),
        ("Surrey Hills", "Giornata fuori porta", "Singletrack tecnico, salite di gesso, il miglior mountain bike del sud-est inglese. Uscite fisse del sabato. Si parte insieme in macchina da Winchester."),
        ("Winchester", "Locale &middot; Infrasettimanale", "Giri di allenamento da St Catherine&rsquo;s Hill o dalla zona di Lainston House. Uscite brevi il venerd&igrave; o il marted&igrave;."),
        ("Valtellina, Alpi", "Viaggi della comunit&agrave;", "La nostra base alpina. Oltre 50 percorsi, vero terreno di montagna. Viaggi della comunit&agrave; da Pasqua a ottobre, su manifestazione di interesse."),
    ]) + '<p class="note" data-gap>Abbiamo anche corso la Wines2Whales in Sudafrica e pedalato in Dolomiti. I Fab Riders guardano lontano.</p>') + section("""
<div class="prose">
<h2>In pausa: il ciclocross</h2>
<p>Il ciclocross &egrave; qualcosa che voglio esplorare con le mie figlie: fango, ostacoli, smontate, risate. Per ora &egrave; in pausa, perch&eacute; non c&rsquo;&egrave; il tempo per farlo bene. Ci torneremo.</p>
<h2 data-gap>Cosa portare</h2>
<ul class="list">
<li>Mountain bike in buone condizioni (front o full suspension)</li>
<li>Casco, obbligatorio</li>
<li>Acqua e qualcosa da mangiare</li>
<li>Camera d&rsquo;aria di scorta, pompa e attrezzi base</li>
<li>Abbigliamento a strati adatto alle condizioni</li>
</ul>
<p class="note">Ti serve un tagliando alla bici prima di venire? Chiedici. Conosciamo un ottimo meccanico.</p>
</div>""") + section("""
<div class="callout"><h3>Pronto a pedalare?</h3><p>Nessun sistema di prenotazione. Nessuna quota. Scrivici e vieni a un&rsquo;uscita.</p><a class="btn" href="join-it.html">Vieni a un giro &rarr;</a></div>""")

    # ---------------- Climb ----------------
    climb = head("Arrampicata", "Pareti indoor e falesie all&rsquo;aperto. Costruire forza, tecnica e fiducia, un movimento alla volta.") + section("""
<div class="prose">
<h2>Perch&eacute; arrampichiamo</h2>
<p>L&rsquo;arrampicata riduce tutto all&rsquo;essenziale. Tu, la roccia e il problema che hai davanti. Non puoi nascondere i tuoi punti deboli. Non ci sono scorciatoie. Solo un riscontro onesto su dove sei e su cosa devi lavorare.</p>
<p>&Egrave; anche profondamente sociale. Fare sicura richiede fiducia. Scambiarsi i consigli crea legami. Festeggiare una via riuscita crea comunit&agrave;. Arrampichiamo insieme perch&eacute; ci rende migliori, come arrampicatori e come persone.</p>
<h2 data-gap>Il percorso</h2>
<p>Quest&rsquo;anno ho fatto 7a a vista in palestra e ci sono andato vicino all&rsquo;aperto. Dopo una stagione di recupero, i miei obiettivi per il 2027 sono 7a+ a vista, 7b lavorato, ed E2-E3 in trad all&rsquo;aperto, possibilmente su vie di pi&ugrave; tiri. Sono Mountain Leader qualificato, sto lavorando per il brevetto di Rock Climbing Instructor e sto registrando giornate per diventare International Mountain Leader. I viaggi dell&rsquo;anno prossimo a Bergen e Karpathos, e giornate sulle Alpi come le ferrate e i bivacchi in Schiara di quest&rsquo;anno, fanno parte di quel registro. Lo condivido non come credenziale ma come contesto: anch&rsquo;io sono in cammino, e sei il benvenuto a unirti ovunque tu sia nel tuo.</p>
<p>Che tu tocchi una presa di plastica per la prima volta o stia lavorando il tuo grado pi&ugrave; duro, qui c&rsquo;&egrave; spazio.</p>
</div>""") + section("""
<h2>Tipi di uscita</h2>
<div class="prose"><h3>Sessioni indoor</h3><p>Sessioni fisse al <a href="place-parthian-southampton-it.html">Parthian di Southampton</a> il luned&igrave;, il mercoled&igrave; e il venerd&igrave; sera. Forza e tecnica tutto l&rsquo;anno, con qualunque tempo.</p>
<h3 data-gap>Falesie all&rsquo;aperto, Regno Unito</h3></div>""" + places([
        ("Portland", "Costa del Dorset", "Arrampicata sportiva di livello mondiale sul calcare del Dorset. Falesie sul mare, vie dure, ambiente straordinario. Vale sempre il viaggio."),
        ("Swanage", "Costa del Dorset", "Calcare sul mare con qualcosa per ogni grado. Un posto bellissimo. Uno dei preferiti della comunit&agrave; per le giornate all&rsquo;aperto."),
    ]) + """
<div class="prose" data-gap><h3>Arrampicata alpina</h3><p>Vie lunghe in Dolomiti e in Valtellina. Giornate pi&ugrave; lunghe, pi&ugrave; esposizione, soddisfazioni pi&ugrave; profonde. Viaggi occasionali della comunit&agrave; per arrampicatori esperti. Il calcare dolomitico non ha niente a che vedere con quello inglese.</p></div>""") + section("""
<div class="prose">
<h2>Cosa aspettarsi</h2>
<ul class="list">
<li><strong>Atmosfera di supporto:</strong> niente ego, nessuna pressione. Provaci forte, cadi, riprova.</li>
<li><strong>Livelli misti:</strong> ognuno trova qualcosa su cui lavorare.</li>
<li><strong>Materiale:</strong> indoor, scarpette a noleggio in palestra se servono. All&rsquo;aperto, facci sapere cosa hai.</li>
<li><strong>Principianti benvenuti, davvero:</strong> ti facciamo arrampicare in sicurezza dalla prima sessione.</li>
</ul></div>""") + section("""
<div class="callout"><h3>Vieni a una sessione</h3><p>Prima volta in parete? Diccelo. Faremo in modo che tu esca con la voglia di tornare.</p><a class="btn" href="join-it.html">Vieni a una sessione &rarr;</a></div>""")

    # ---------------- Ski ----------------
    ski = head("Sci", "Avventure invernali sulle Alpi. Dalle giornate in pista allo scialpinismo fuoripista.") + section("""
<div class="prose">
<h2>La montagna d&rsquo;inverno</h2>
<p>Non c&rsquo;&egrave; niente come le Alpi d&rsquo;inverno. La scala. Il silenzio. Il modo in cui una montagna si trasforma sotto la neve. Che tu stia curvando sulle piste battute, esplorando il fuoripista con gli sci da alpinismo o cercando linee fresche, l&rsquo;inverno in montagna &egrave; avventura allo stato puro.</p>
<h2 data-gap>Cosa proponiamo</h2>
<h3>Giornate in pista</h3>
<p>Giornate di gruppo nei comprensori della Valtellina e delle Alpi. Sciare insieme, fermarsi per pranzi in quota, condividere l&rsquo;esperienza. Tutti i livelli, dagli intermedi sicuri agli sciatori esperti.</p>
<h3>Scialpinismo</h3>
<p>Per chi vuole andare pi&ugrave; a fondo: guadagnarsi le curve fuoripista. Salire con le pelli, scendere, trovare la propria linea. Servono allenamento, conoscenza del rischio valanghe e l&rsquo;attrezzatura giusta. Gruppi pi&ugrave; piccoli, avventure pi&ugrave; grandi.</p>
<h3>Uscite nel Regno Unito</h3>
<p>Quando la Scozia regala neve, andiamo a nord. Qualche sessione su pista sintetica per allenarsi fuori stagione e prepararsi ai viaggi.</p>
</div>""") + section("""
<h2>La nostra base in Valtellina</h2>
<p class="prose">La nostra base alpina d&agrave; accesso a sci di livello mondiale senza la folla. Bormio, Livigno e la Valle dei Forni, tutti a portata di mano. E terreno da scialpinismo che non ha niente da invidiare al resto delle Alpi.</p>""" + places([
        ("Bormio", "Pista + Scialpinismo", "Grande dislivello, ottima variet&agrave; di piste e vero fuoripista quando le condizioni lo permettono. La nostra base principale durante i viaggi invernali."),
        ("Livigno", "Pista", "Comprensorio in quota con neve affidabile. Adatto a sciatori intermedi e avanzati. Raggiungibile in giornata dalla Valtellina."),
        ("Valle dei Forni", "Scialpinismo", "Sopra Santa Caterina, la Valle dei Forni si apre su alcuni dei migliori itinerari di scialpinismo d&rsquo;Europa. &Egrave; questo che ci porta qui."),
        ("Scialpinismo fuoripista", "Guadagnarsi le curve", "Terreno da scialpinismo in tutta la Valtellina. Servono attrezzatura da scialpinismo e kit di autosoccorso in valanga. Gruppi pi&ugrave; piccoli, soddisfazioni pi&ugrave; grandi."),
    ]) + '<p data-gap>Nel 2027 i nostri viaggi di scialpinismo sono a <strong>febbraio</strong>, <strong>marzo</strong> e <strong>maggio</strong>. <a href="2027-it.html">Guarda il programma &rarr;</a></p>') + section("""
<div class="prose">
<h2>Cosa ti serve</h2>
<ul class="list">
<li><strong>Sci in pista:</strong> almeno sicuro sulle piste rosse. Attrezzatura tua o a noleggio sul posto.</li>
<li><strong>Scialpinismo:</strong> buon allenamento, attrezzatura da scialpinismo, kit di autosoccorso in valanga (ARTVA, sonda, pala). Preferibile qualche esperienza fuoripista.</li>
<li><strong>Tutti i viaggi:</strong> assicurazione di viaggio che copra gli sport invernali. Flessibilit&agrave; per le finestre di bel tempo.</li>
</ul></div>""") + section("""
<div class="callout"><h3>Ti interessa un viaggio invernale?</h3><p>Scrivici per sapere del prossimo viaggio in Valtellina o della prossima giornata di scialpinismo.</p><a class="btn" href="join-it.html">Scrivici &rarr;</a></div>""")

    # ---------------- Where We Gather ----------------
    gather = head("Dove ci ritroviamo", "Fab Rides non ha una sede. Ha una geografia: un paesaggio sciolto e in movimento di parcheggi, falesie, partenze di sentieri, rifugi e qualche pub eccezionale.") + section("""
<div class="prose">
<h2>Winchester, la base</h2>
<p>Quasi tutti partiamo da Winchester. La citt&agrave; sta al margine di un bel terreno: 40 minuti dal Queen Elizabeth Country Park, un&rsquo;ora e mezza dalle Surrey Hills e da Portland. Per la bici ci troviamo al parcheggio del QECP, oppure al Battery di Oliver&rsquo;s Battery o da Fab&rsquo;s Cave per i giri locali a West Wood. Per l&rsquo;arrampicata, al Parthian di Southampton il luned&igrave;, il mercoled&igrave; e il venerd&igrave; sera.</p>
<p><a href="place-winchester-it.html">Scopri di pi&ugrave; sui giri da Winchester &rarr;</a></p>
<p>Dopo quasi ogni uscita: il pub pi&ugrave; vicino alla partenza del sentiero, oppure un caff&egrave; da qualche parte sulla strada del ritorno. Il dopo giro non si salta.</p>
</div>""") + section("<h2>Sud-est dell&rsquo;Inghilterra</h2>" + places([
        ("Queen Elizabeth Country Park", "MTB &middot; Hampshire", "La nostra base locale. Flow trail, pump track e discese enduro. La scelta fissa del venerd&igrave; mattina e della domenica. Ritrovo al parcheggio, confermato di volta in volta su Signal."),
        ("Surrey Hills", "MTB &middot; Surrey", "Le uscite fuori porta del sabato. Box Hill, Leith Hill, Holmbury: vero singletrack in boschi bellissimi. Si parte insieme in macchina da Winchester. Uno dei posti dove andiamo pi&ugrave; spesso."),
        ("Portland", "Arrampicata &middot; Dorset", "Arrampicata sportiva di livello mondiale sul calcare del Dorset. Falesie sul mare, vie dure, ambiente straordinario. Gite in giornata quando le condizioni sono buone."),
        ("Swanage", "Arrampicata &middot; Dorset", "Calcare sul mare con qualcosa per ogni grado. Posto bellissimo, arrampicata varia. Uno dei preferiti della comunit&agrave; per le giornate all&rsquo;aperto."),
        ("Parthian Southampton", "Indoor &middot; Tutto l&rsquo;anno", "Luned&igrave;, mercoled&igrave; e venerd&igrave; sera. Pareti gradate per tutti i livelli, e il posto dove la maggior parte di chi inizia con noi muove i primi passi prima di andare all&rsquo;aperto."),
    ])) + section("""<h2>Le Alpi, la base in Valtellina</h2>
<p class="prose">Le Alpi non sono una meta che visitiamo ogni tanto. Fanno parte di come Fab Rides pensa e si muove. Abbiamo una base in Valtellina, vicino al Lago di Como, e una in Dolomiti, che fanno da perno ai nostri viaggi stagionali.</p>""" + places([
        ("Valtellina e Val di Mello", "MTB + Arrampicata", "Oltre 50 percorsi in MTB nella valle e sulle cime intorno. Tre tipi di roccia: il granito della Val di Mello, il Verrucano rosso porpora della Valgerola e il calcare del Lago di Como. Viaggi da Pasqua a ottobre."),
        ("Valgerola / Val Tartano / Spluga / Maloja", "Sci", "Sci di livello mondiale senza comprensori affollati. Viaggi della comunit&agrave; a febbraio e marzo 2027. Terreno da scialpinismo che non ha niente da invidiare al resto delle Alpi."),
        ("Dolomiti", "Arrampicata + MTB + Sci", "Pale di San Martino. Tre Cime di Lavaredo. Terreno iconico per arrampicate di pi&ugrave; giorni e enduro. Dove le avventure crescono di scala."),
        ("Lago di Como", "Arrampicata + Escursionismo", "Arrampicata su calcare e vie lunghe intorno a Lecco, il Sentiero del Viandante lungo la sponda, e camminate che finiscono in buoni ristoranti sopra Dervio, Bellano e Varenna."),
    ])) + section("""<h2>Nuovi orizzonti</h2>
<p class="prose">Siamo sempre in cerca del prossimo posto che valga la pena condividere.</p>""" + places([
        ("Bergen, Norvegia", "In esplorazione", "Stiamo esplorando le montagne e i fiordi intorno a Bergen, a partire da un viaggio esplorativo in solitaria ad aprile 2027. <a href=\"trip-bergen-2027-it.html\">Conosci Bergen? Mandami un consiglio &rarr;</a>"),
        ("Karpathos del nord e Saria, Grecia", "L&rsquo;anno prossimo", "I nostri primi due viaggi sono previsti per l&rsquo;anno prossimo: escursionismo, scrambling e vita piena all&rsquo;estremit&agrave; nord, selvaggia, di Karpathos e a Saria, l&rsquo;isoletta appena oltre lo stretto. <a href=\"trip-karpathos-2027-it.html\">Guarda i progetti 2027 &rarr;</a>"),
    ])) + section("""
<div class="prose">
<h2>Oltre l&rsquo;Europa</h2>
<p>I Fab Riders vanno pi&ugrave; lontano quando si presenta l&rsquo;occasione giusta. Nel 2025 un gruppo di noi ha corso la <a href="place-wines2whales-it.html">Wines2Whales</a> in Sudafrica: tre giorni di MTB attraverso le Winelands. Gli organizzatori, la cultura, le persone erano eccezionali. Stiamo costruendo le basi per tornarci pi&ugrave; forti, questa volta con un gruppo pi&ugrave; grande da Winchester e dalle Dolomiti.</p>
<p>I viaggi internazionali si fanno quando il gruppo giusto e l&rsquo;evento giusto si allineano. Se ti interessano le prossime avventure, <a href="join-it.html">scrivici</a>.</p>
</div>""") + section("""
<div class="prose">
<h2>Dopo il giro</h2>
<blockquote>Met&agrave; delle relazioni si costruisce dopo il giro. Il sentiero &egrave; l&rsquo;inizio; il resto &egrave; la conversazione.</blockquote>
<p>La sosta al pub, il caff&egrave;, il bicchiere di vino alla fine di una lunga giornata in montagna. Non sono un ripensamento. Fanno parte di quello che rende Fab Rides quello che &egrave;.</p>
<p>Curioso di Fab Wines, la comunit&agrave; parallela nata dallo stesso spirito, solo con le bottiglie al posto delle bici? Visita <a href="https://fab-wines.co.uk">fab-wines.co.uk</a>.</p>
</div>""")

    # ---------------- Join ----------------
    join = head("Unisciti alla comunit&agrave;", "Nessun modulo d&rsquo;iscrizione. Nessun abbonamento. Nessuno standard di prestazione. Vieni, vai al tuo ritmo, e vedi se questa &egrave; la tua gente.") + winter_notice("#contact") + section("""
<div class="prose">
<h2>Come funziona</h2>
<p>Fab Rides vive su un gruppo Signal (<a href="https://fabrizio.deliberali.com/idea1">non usiamo WhatsApp</a>), sul passaparola e sulle note che escono ogni venerd&igrave;. Quando c&rsquo;&egrave; un&rsquo;uscita, viene annunciata. Se puoi, vieni. Semplice.</p>

<h3>Il ritmo della settimana</h3>
</div>""" + rhythm_note() + table(["Giorno", "Attivit&agrave;", "Dove", "Per chi"], [
        ["<strong>Luned&igrave;, mercoled&igrave; e venerd&igrave; sera</strong>", "Arrampicata indoor", "Parthian Southampton", "Tutti i livelli"],
        ["<strong>Venerd&igrave; mattina</strong>", "Giro locale in MTB", "QECP o Winchester", "Orari flessibili, habitu&eacute;"],
        ["<strong>Sabato</strong>", "Uscita principale o giornata in falesia", "Surrey Hills, Portland o in zona", "Aperta a tutti"],
        ["<strong>Domenica mattina</strong>", "Giro o corsa per famiglie", "QECP o Winchester", "Famiglie, chi ha iniziato da poco"],
        ["<strong>Viaggi stagionali</strong>", "Alpi, Dolomiti, avventure internazionali", "Valtellina, Sudafrica e oltre", "Su manifestazione di interesse"],
    ]) + '<p class="note" data-gap>Le uscite si confermano a met&agrave; settimana su <a href="https://signal.org">Signal</a>. Scrivici e ti aggiungiamo al gruppo.</p>') + section("""
<div class="prose">
<h2>Partecipare</h2>
<p>Mountain bike, arrampicata, scrambling e scialpinismo comportano un rischio di infortunio, e in montagna anche peggio. Chi si unisce a noi partecipa a proprio rischio ed &egrave; responsabile della propria sicurezza, della propria attrezzatura e delle proprie decisioni. Sii onesto con noi sulla tua esperienza e sulla tua forma, cos&igrave; possiamo suggerirti la giornata giusta.</p>
<p>Le giornate di Fab Rides sono informali. Condividiamo capacit&agrave; ed esperienza da amici; niente di tutto questo &egrave; accompagnamento o insegnamento professionale, a meno che non te lo diciamo per iscritto. I bambini partecipano con un genitore o tutore che resta responsabile per loro.</p>
<p>Assicurati di essere coperto per quello che vuoi fare, compreso il soccorso in montagna quando siamo all&rsquo;estero.</p>
<p class="note">Questa &egrave; una traduzione: in caso di dubbio fa fede la versione inglese di questa pagina.</p>
<h3>Costi, in trasparenza</h3>
<p>Fab Rides non &egrave; qui per fare profitto. Quando una giornata o un viaggio ha costi reali, li dividiamo in modo equo e trasparente: viaggio, alloggio, guide quando le usiamo, e la formazione che ci tiene al sicuro. Saprai quanto costa una cosa, e cosa copre, prima di impegnarti. Coprire quei costi tiene in vita Fab Rides. Creare valore per chi viene con noi &egrave; il motivo per cui lo facciamo.</p>
<p><a href="how-it-works-it.html">Chi guida e chi paga, per ogni tipo di giornata &rarr;</a></p>
</div>""") + section("""
<h2>Chi si unisce</h2>
<div class="grid">
  <div class="card"><h4>Chi inizia</h4><p>Non sei mai andato in mountain bike o non hai mai arrampicato all&rsquo;aperto? Diccelo. Ti troviamo l&rsquo;uscita giusta.</p></div>
  <div class="card"><h4>Famiglie</h4><p>Le mie figlie pedalano e arrampicano con noi. La domenica mattina il ritmo &egrave; da famiglia. L&rsquo;outdoor comincia a casa.</p></div>
  <div class="card"><h4>Cercatori d&rsquo;avventura</h4><p>Pronto a fare di pi&ugrave;? Viaggi sulle Alpi, gare internazionali, traversate di pi&ugrave; giorni. La comunit&agrave; guarda lontano.</p></div>
</div>""") + section("""
<div class="prose">
<h2>La tua prima uscita</h2>
<ul class="list">
<li>Dicci che &egrave; la tua prima volta. Ti spieghiamo tutto prima di partire.</li>
<li>Nessuno resta indietro. Pedaliamo insieme, ci raggruppiamo, aspettiamo agli incroci.</li>
<li>Porta l&rsquo;attrezzatura giusta. Vedi le pagine <a href="ride-it.html">Bici</a>, <a href="climb-it.html">Arrampicata</a> e <a href="ski-it.html">Sci</a> per i dettagli.</li>
<li>Resta per un caff&egrave; o una sosta al pub dopo.</li>
<li>Fai domande su percorsi, attrezzatura, tecnica. Ci piace parlarne.</li>
</ul></div>""") + section(f"""
<div class="callout" id="contact">
<h2>Scrivici</h2>
<p>Il modo pi&ugrave; semplice per unirti &egrave; scriverci direttamente. Nessuna candidatura, nessuna lista d&rsquo;attesa. Solo una conversazione su cosa ti piacerebbe fare e su quando c&rsquo;&egrave; la prossima uscita adatta.</p>
<p class="contact-line">Scrivi a <a href="mailto:{EMAIL}?subject=Unirmi%20a%20Fab%20Rides"><code>{EMAIL}</code></a> dicendoci cosa ti piacerebbe fare (bici, arrampicata, sci) e ti aggiungiamo al gruppo Signal. Puoi scriverci in italiano.</p>
<div class="btn-row"><a class="btn" href="mailto:{EMAIL}?subject=Unirmi%20a%20Fab%20Rides">Scrivi a Fab Rides</a></div>
</div>
<div class="prose" data-gap>
<p>Le riflessioni settimanali di Fabrizio sono nelle <a href="{FFFN}"><strong>Fab&rsquo;s Friday Field Notes</strong></a> (in inglese). Spesso la comunit&agrave; si ritrova intorno alle idee e alle esperienze condivise l&igrave;.</p>
<blockquote>L&rsquo;outdoor comincia a casa. A volte l&rsquo;avventura pi&ugrave; importante &egrave; il giro della domenica mattina con i tuoi figli su una bridleway fangosa dell&rsquo;Hampshire.<footer>Fabrizio, Fab Rides</footer></blockquote>
</div>""")

    return {
        "index-it.html": ("Fab Rides", "Pedaliamo. Arrampichiamo. Esploriamo. Una comunit&agrave; di appassionati di outdoor, dai sentieri dell&rsquo;Hampshire alle creste delle Dolomiti.", home),
        "ride-it.html": ("Bici | Fab Rides", "Mountain bike in compagnia. Niente ego. Nessuno resta indietro. Solo bei sentieri e compagnia migliore.", ride),
        "climb-it.html": ("Arrampicata | Fab Rides", "Pareti indoor e falesie all&rsquo;aperto. Costruire forza, tecnica e fiducia, un movimento alla volta.", climb),
        "ski-it.html": ("Sci | Fab Rides", "Avventure invernali sulle Alpi. Dalle giornate in pista allo scialpinismo fuoripista.", ski),
        "where-we-gather-it.html": ("Dove ci ritroviamo | Fab Rides", "Parcheggi, falesie, partenze di sentieri, rifugi: la geografia di Fab Rides, da Winchester alla Valtellina.", gather),
        "join-it.html": ("Unisciti a noi | Fab Rides", "Nessun modulo d&rsquo;iscrizione. Nessun abbonamento. Vieni e vedi se questa &egrave; la tua gente.", join),
    }
