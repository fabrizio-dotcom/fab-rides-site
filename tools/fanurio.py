"""San Fanurio (Agios Fanourios): a secular reading of an Orthodox saint as an icon for Fab Rides.
English and Italian. tools/build.py calls build(h) and adds both pages.
First version, Dec 2026: written with an AI assistant, published as an open draft that readers can improve.
External sources are named as plain text: their domains are not on the approved link list."""


def build(h):
    head, section, EMAIL = h.head, h.section, h.EMAIL
    FFFN = h.FFFN
    subject = "San%20Fanurio"

    def prose(blocks):
        out = []
        for title, paras in blocks:
            out.append(f"<h2>{title}</h2>")
            for p in paras:
                out.append(p if p.startswith("<") else f"<p>{p}</p>")
        return '<div class="prose">' + "".join(out) + "</div>"

    def sources(title, items):
        return f'<div class="prose"><h2>{title}</h2><ul class="list">' + "".join(f"<li>{i}</li>" for i in items) + "</ul></div>"

    # ---------------- English ----------------
    en_body = head("Fanourios, the Saint of Things Found",
                   "A secular reading of an Orthodox saint, and why Fab Rides keeps him close.") \
        + section(f"""<div class="notice">
<p class="eyebrow">How this page came about</p>
<h2>Found on Karpathos</h2>
<p>I found Fanourios on Karpathos, where I had gone on my own. A friend introduced him to me and touched a very intimate chord. Another friend reminded me of him, and that set this piece going.</p>
<p>On that island, through long days in the heat and a channel I couldn&rsquo;t swim, I found something of myself I had been missing for a long time. Fanourios is the saint of things found. I&rsquo;m going back, and what I found is meant to be shared, the way a Fanouropita is shared.</p>
<p>Maybe you&rsquo;ve lost something too: a pace, a place, a version of yourself you haven&rsquo;t seen in years. Read this as an invitation to go and look. Go alone if you need to, then come back and tell us what you found.</p>
<p>I wrote it with the help of an AI assistant, Claude. I brought the question, the places, the mountain days and the story of how I met him. The history and most of the philosophical references came out of that conversation, and I checked what I could against the sources listed at the end. I&rsquo;m neither a theologian nor a philosopher.</p>
<p>So treat it as a first version. If you know Fanourios, the Fanouropita or the thinkers quoted here better than I do, or you spot a mistake, write to me. I&rsquo;ll correct the page, add what you share and credit you if you&rsquo;d like. <em>Fabrizio</em></p>
<div class="btn-row"><a class="btn" href="mailto:{EMAIL}?subject={subject}">Send feedback &rarr;</a></div>
</div>""") \
        + section(prose([
            ("Why a Saint", [
                "Fanourios can be an icon for Fab Rides without anyone having to believe in him. It&rsquo;s enough to take him seriously the way you take a myth seriously: as a shape people built to say something true about themselves.",
                "In 1841 Ludwig Feuerbach argued that theology, read closely, is anthropology. What a community asks of a saint tells you what it is afraid to lose.",
                "In Greece and Cyprus people ask Fanourios for one thing, in a thousand versions: <em>help me find it</em>. A ring, a son who emigrated, a job, the road home, themselves. Anyone who spends time in the mountains knows that question.",
            ]),
            ("A Saint With No Biography", [
                "All we know of Fanourios is what one image shows. There is no ancient <em>Life</em>, no certain relic, no date of birth. There is an icon found in ruins, and a whole life read out of it.",
                "The tradition says that on Rhodes, while the city walls were being rebuilt, workers came across a ruined church. Inside were many icons, so worn that the faces and inscriptions were lost. One was intact: a young soldier holding a cross and a lit candle. The Metropolitan of Rhodes, Nilus, read the name written around the figure: Fanourios. The Synaxarion places the find around 1500; other sources put it in the mid-fourteenth century.",
                "Around the central figure were twelve scenes of martyrdom: questioning, beatings, prison, fire. From them the bishop concluded that the young man was a martyr, without knowing where or when he had suffered. His biography is a reading. Someone looked hard at a picture and drew a story out of it.",
                "Usually a saint lives first and is painted later. Fanourios runs the other way: painted, lost, found, and only then known. His Greek title says as much: <em>Neofan&iacute;s</em>, the newly appeared. He begins to exist when someone sees him.",
            ]),
            ("Phain&#333;: To Bring to Light", [
                "The name comes from the Greek verb <em>phain&#333;</em>, to bring to light, to reveal. <em>Phenomenon</em> shares the root: in Greek it means what shows itself. The saint of lost things carries in his name the word that twentieth-century philosophy borrowed for phenomenology.",
                "Husserl asked us to go back to the things themselves, to look at what appears before explaining it. Heidegger read the Greek word for truth, <em>al&eacute;theia</em>, as unconcealment: truth as something that steps out of the shadow. Seen from here, Fanourios is the patron of that movement. He brings out what was already there.",
                "Anyone who prays to Fanourios knows a practical detail. To find something you have to stop, retrace your steps and look calmly at the places you&rsquo;ve already looked. Read without faith, the prayer works because it makes you slow down. Simone Weil called attention the rarest and purest form of generosity. Fanourios is a saint of attention first, and of miracles second.",
                "In the mountains we know this. The cairn disappears in the fog above Valgerola and comes back only when you stop rushing and read the ground. A skinning line in the Orobie is read the same way, one slope at a time. And there is a quieter kind of revealing. Some of us had never skied when we first went up on skins, and they are ski tourers now. The ability was already theirs; the day brought it into view. That is <em>phain&#333;</em> too.",
            ]),
            ("The Candle on the Cross", [
                "In the icon Fanourios holds a candle. It&rsquo;s a small, personal light that reaches a few metres: enough for the next step, never the whole valley.",
                "Tradition reads the flame as a memory of his martyrdom: one of the twelve scenes shows him in the fire, hands raised. There&rsquo;s another reading. The German Enlightenment called itself <em>Aufkl&auml;rung</em>, a clearing of light, and Kant summed it up as the courage to use your own reason. A candle held in your own hand is an honest image of that courage. Nobody holds it for you, and if it goes out you&rsquo;re the first to know.",
                "Anyone who has left at four in the morning for a climb in the Dolomites knows this light. The head torch lights a circle of scree and hard snow, and everything else is dark. You keep going, one circle at a time, until dawn makes the lamp pointless. Fanourios with his candle is the patron of those starts.",
                f"Then there is the word <em>martyr</em>. In Greek, <em>m&aacute;rtys</em> simply means witness: someone who saw something and tells it, even when it costs. Take away the violent death and an ethic remains: come back and tell what you saw, accurately. That is what <a href=\"{FFFN}\">Fab&rsquo;s Friday Field Notes</a> try to do.",
            ]),
            ("The Fanouropita: A Gift That Breaks the Ledger", [
                "The most philosophical part of the cult is a cake. Whoever asks for a grace bakes a Fanouropita, has it blessed and gives it away: to family, friends, the poor. Those who eat it are asked for a prayer for the saint&rsquo;s mother.",
                "The legend says she was a mean woman who never gave alms. Fanourios, saint as he was, couldn&rsquo;t save her on his own, so he asks for help from everyone who receives a grace. The structure is surprising. You settle what you owe by giving to others, and the benefit goes to someone who never gave anything.",
                "In <em>The Gift</em> (1925) Marcel Mauss showed that in traditional societies a gift creates an obligation: to give, to receive, to give back. The Fanouropita moves the giving back. You pass it on to others, and the last in line is the very person who broke the chain. An atheist can sign up to that idea of grace: generosity matters most towards those who haven&rsquo;t earned it.",
                "The recipe has something to say too. No eggs, no butter, no milk: it&rsquo;s a fasting cake, made with flour, oil, sugar, orange juice and spices that anyone has in the cupboard. It keeps, slices cleanly and travels in a rucksack. It might have been designed to be shared at a hut, or on a car bonnet at the end of a day.",
            ]),
            ("The Soldier and the Scroll", [
                "Fanourios is painted as a young Roman soldier, of an odd kind. His story, as the twelve scenes tell it, is about refusing an order. Before the magistrate he will not deny what he believes. He has a soldier&rsquo;s discipline without blind obedience.",
                "In the mountains we need both. Discipline: checking kit, keeping to times, waiting at the junction for whoever is behind. And the ability to say no: to the summit when the weather turns, to everyone&rsquo;s track when the snow won&rsquo;t hold, to the group&rsquo;s pace when your body says otherwise. Fanourios stays true to himself inside a structure.",
                "The red cloak is what you see from far away. On a glacier or in a winter wood, red is the colour of someone who wants to be found.",
                "In his left hand he holds a scroll. In Orthodox icons a scroll usually carries a text: a prophecy, a verse. Tradition left nothing to write on his. We read it as a scroll still to be written. Each day out adds a line, and the story makes sense only afterwards, the way Bishop Nilus read the icon.",
            ]),
            ("What Fanourios Means for Fab Rides", [
                "Fab Rides is changing shape. The group stays, and there will be more room for exploring on your own. Fanourios gives that change a clear form: go out alone to look, come back and share what you found. It is the logic of the Fanouropita. The grace is personal, and the cake is for everyone.",
                "In <em>A Field Guide to Getting Lost</em>, Rebecca Solnit picks up an idea from Walter Benjamin: getting lost well is an art you learn. You find nothing if you never leave the known path. Fanourios is the saint of those who lose things, search and come back.",
                "Four principles follow:",
                "<ol class=\"list\">"
                "<li><strong>Bring it to light.</strong> Whoever leads a day out makes people&rsquo;s abilities visible. A first summit on skins is a discovery for the person who makes it.</li>"
                "<li><strong>Carry your own light.</strong> Everyone brings their own head torch and makes their own calls. The group is a network of candles.</li>"
                "<li><strong>Nobody stays lost.</strong> Exploring alone works only if there is somewhere we meet again: the junction where we wait, the hut, the car park.</li>"
                "<li><strong>What you find, you share.</strong> A place found alone, a new line, a thought that ripened on a climb: they come back to the group like a slice of cake, including for those who weren&rsquo;t there that day.</li>"
                "</ol>",
                "There&rsquo;s a geography to this too. The cult of Fanourios began on Rhodes, in the Dodecanese, and spread to Crete and the rest of Greece. I met him on Karpathos, the neighbouring island, and <a href=\"trip-karpathos-2027.html\">Karpathos</a> is where we&rsquo;re heading in 2027.",
            ]),
            ("Objections", [
                "A secular icon taken from a living faith carries two risks: offending believers, and sliding into postcard folklore. Both deserve naming.",
                "The first is real. In Greece and Cyprus thousands of people bake the Fanouropita in earnest, with a real prayer. Fab Rides borrows a shape from that practice and has no wish to mock a faith. In practice: no copies of the Orthodox icon on shirts or logos. If we ever use a sign, it will be our own, drawing on the candle, the red and the scroll.",
                "The second is subtler. In <em>Religion for Atheists</em>, Alain de Botton suggested that non-believers adopt religious rites and practices. Many critics replied that a rite without belief becomes decoration. That&rsquo;s a fair point. A secular rite holds up only if it does something: if the cake really is shared, and we really do wait at the junction.",
                "Finally, a story from Cyprus keeps everyone grounded. Near a chapel of Agios Fanourios on the north coast lie fossil bones of dwarf hippos. For centuries locals took them for the saint&rsquo;s relics and ground them into healing drinks. In 1972 palaeontologists named the species <em>Phanourios minutus</em>. The saint of revelation ended up naming a hippo. We often find what we were already looking for, believers and builders of secular icons alike.",
            ]),
            ("Three Ideas to Try", [
                "These are ideas we haven&rsquo;t put in the calendar yet. Tell us what you think.",
                "<ul class=\"list\">"
                "<li><strong>27 August</strong>, the saint&rsquo;s feast day: a late-summer day out where each of us goes our own way in the morning and we meet again in the afternoon.</li>"
                "<li><strong>A Fanouropita</strong> whenever someone finds something: a first summit, a new line, a place discovered alone. Whoever found it brings the cake.</li>"
                "<li><strong>A standing question in the Field Notes</strong>: what did you find this week? An object, a habit, an idea lost along the way.</li>"
                "</ul>",
                "Nobody needs to believe that Fanourios exists. His question, <em>help me find it</em>, is the one that gets us out of the door at four in the morning.",
            ]),
        ])) \
        + section(sources("Sources", [
            "OrthodoxWiki, &ldquo;Phanourios&rdquo;: the discovery of the icon on Rhodes and the feast day, 27 August.",
            "Municipality of Rhodes, the church of Agios Fanourios in the Medieval Town: the cult spreading from Rhodes to Crete.",
            "Pemptousia, &ldquo;Saint Martyr Fanourios&rdquo;, and Greek City Times, &ldquo;Saint Fanourios&rdquo; (27 August 2024): Bishop Nilus and the twelve scenes.",
            "Wikipedia, &ldquo;Phanourios the Newly Revealed&rdquo;: the chapel in Cyprus and <em>Phanourios minutus</em>.",
            "Ludwig Feuerbach, <em>The Essence of Christianity</em> (1841); Marcel Mauss, <em>The Gift</em> (1925); Rebecca Solnit, <em>A Field Guide to Getting Lost</em> (2005); Alain de Botton, <em>Religion for Atheists</em> (2012).",
        ])) \
        + section(f"""<div class="callout"><h3>Help us improve this page</h3>
<p>A correction, a source, a Fanouropita recipe from your family, a better idea for a ritual: all welcome.</p>
<div class="btn-row"><a class="btn" href="mailto:{EMAIL}?subject={subject}">Write to Fab &rarr;</a><a class="btn ghost" href="join.html">Join us</a></div></div>""")

    # ---------------- Italiano ----------------
    it_body = head("San Fanurio, il santo di ci&ograve; che si ritrova",
                   "Una lettura laica di un santo ortodosso, e perch&eacute; Fab Rides lo tiene vicino.") \
        + section(f"""<div class="notice">
<p class="eyebrow">Come &egrave; nata questa pagina</p>
<h2>Ritrovato a Karpathos</h2>
<p>Ho trovato Fanurio a Karpathos, dove ero andato da solo. Un&rsquo;amica me lo ha fatto conoscere e ha toccato una corda molto intima. Un&rsquo;altra amica me lo ha ricordato, ed &egrave; da l&igrave; che &egrave; partito questo testo.</p>
<p>Su quell&rsquo;isola, tra lunghe giornate nel caldo e un canale che non sono riuscito ad attraversare a nuoto, ho ritrovato una parte di me che mi mancava da tanto tempo. Fanurio &egrave; il santo di ci&ograve; che si ritrova. Ci torno, e ci&ograve; che ho trovato va condiviso, come si condivide una Fanouropita.</p>
<p>Forse anche voi avete perso qualcosa: un ritmo, un luogo, una versione di voi che non vedete da anni. Leggete queste righe come un invito ad andare a cercarla. Da soli, se serve, e poi tornate a raccontarci cosa avete trovato.</p>
<p>L&rsquo;ho scritta con l&rsquo;aiuto di un assistente AI, Claude. Io ho portato la domanda, i luoghi, le giornate in montagna e la storia di come l&rsquo;ho incontrato. La storia del santo e la maggior parte dei riferimenti filosofici sono venuti da quella conversazione, e ho verificato quello che potevo sulle fonti elencate in fondo. Non sono un teologo n&eacute; un filosofo.</p>
<p>Prendetela quindi come una prima versione. Se conoscete Fanurio, la Fanouropita o gli autori citati meglio di me, o se trovate un errore, scrivetemi. Corregger&ograve; la pagina, aggiunger&ograve; quello che condividete e vi citer&ograve;, se vi fa piacere. <em>Fabrizio</em></p>
<div class="btn-row"><a class="btn" href="mailto:{EMAIL}?subject={subject}">Mandami un commento &rarr;</a></div>
</div>""") \
        + section(prose([
            ("Perch&eacute; un santo", [
                "San Fanurio pu&ograve; diventare un&rsquo;icona di Fab Rides senza che nessuno debba credere in lui. Basta prenderlo sul serio come si prende sul serio un mito: come una forma che le persone hanno costruito per dire qualcosa di vero su se stesse.",
                "Nel 1841 Ludwig Feuerbach sosteneva che la teologia, letta bene, &egrave; antropologia. Quello che una comunit&agrave; chiede a un santo dice che cosa quella comunit&agrave; teme di perdere.",
                "In Grecia e a Cipro a Fanurio si chiede una cosa sola, declinata in mille modi: <em>fammi ritrovare</em>. Un anello, un figlio emigrato, un lavoro, la strada di casa, se stessi. Chi va in montagna conosce bene questa domanda.",
            ]),
            ("Un santo senza biografia", [
                "Di Fanurio sappiamo solo quello che mostra un&rsquo;immagine. Non c&rsquo;&egrave; una <em>Vita</em> antica, non ci sono reliquie certe, non c&rsquo;&egrave; una data di nascita. C&rsquo;&egrave; un&rsquo;icona ritrovata tra le macerie, e da quell&rsquo;icona &egrave; stata letta un&rsquo;intera esistenza.",
                "La tradizione racconta che a Rodi, mentre si ricostruivano le mura della citt&agrave;, gli operai trovarono una chiesa in rovina. Dentro c&rsquo;erano molte icone, cos&igrave; rovinate che volti e scritte erano illeggibili. Una sola era intatta: un giovane soldato con una croce e una candela accesa. Il metropolita di Rodi, Nilo, lesse il nome scritto attorno alla figura: Fanurio. Il Sinassario colloca la scoperta intorno al 1500; altre fonti la anticipano alla met&agrave; del Trecento.",
                "Attorno alla figura centrale c&rsquo;erano dodici scene di martirio: interrogatori, percosse, la prigione, il fuoco. Da quelle scene il vescovo concluse che si trattava di un martire, pur senza sapere dove n&eacute; quando avesse sofferto. La biografia di Fanurio &egrave; una lettura. Qualcuno ha guardato con attenzione un&rsquo;immagine e ne ha ricavato una storia.",
                "Di solito un santo vive prima e viene dipinto dopo. Fanurio fa il percorso inverso: dipinto, perduto, ritrovato, e solo allora conosciuto. Il suo appellativo greco lo dice: <em>Neofan&iacute;s</em>, il nuovamente apparso. Comincia a esistere nel momento in cui qualcuno lo vede.",
            ]),
            ("Phain&#333;: far apparire", [
                "Il nome Fanurio viene dal verbo greco <em>phain&#333;</em>, far apparire, rivelare. &Egrave; la stessa radice di <em>fenomeno</em>, che in greco significa ci&ograve; che si mostra. Il santo degli oggetti smarriti porta nel nome la parola da cui la filosofia del Novecento ha preso il nome della fenomenologia.",
                "Husserl chiedeva di tornare alle cose stesse, di guardare ci&ograve; che appare prima di spiegarlo. Heidegger rilesse la parola greca per verit&agrave;, <em>al&eacute;theia</em>, come non-nascondimento: la verit&agrave; come qualcosa che esce dall&rsquo;ombra. Visto da qui, Fanurio &egrave; il patrono di questo movimento. Fa emergere ci&ograve; che c&rsquo;era gi&agrave;.",
                "Ogni devoto di Fanurio conosce un dettaglio pratico. Per ritrovare un oggetto bisogna fermarsi, rifare il percorso, guardare con calma i posti gi&agrave; guardati. Letta senza fede, la preghiera funziona perch&eacute; obbliga a rallentare. Simone Weil chiamava l&rsquo;attenzione la forma pi&ugrave; rara e pura della generosit&agrave;. Fanurio &egrave; prima un santo dell&rsquo;attenzione, e solo dopo dei miracoli.",
                "In montagna lo sappiamo. L&rsquo;ometto di pietre sparisce nella nebbia sopra la Valgerola e ricompare solo quando smetti di correre e leggi il terreno. Una traccia con le pelli nelle Orobie si legge allo stesso modo, un pendio alla volta. E c&rsquo;&egrave; una rivelazione pi&ugrave; sottile. Alcuni di noi non avevano mai messo gli sci quando sono saliti la prima volta con le pelli, e oggi sono scialpinisti. La capacit&agrave; era gi&agrave; loro; quella giornata l&rsquo;ha resa visibile. Anche questo &egrave; <em>phain&#333;</em>.",
            ]),
            ("La candela sulla croce", [
                "Nell&rsquo;icona Fanurio tiene in mano una candela. &Egrave; una luce piccola, personale, che rischiara pochi metri: basta per il prossimo passo, mai per la valle intera.",
                "La tradizione legge quella fiamma come memoria del martirio: una delle dodici scene mostra il santo nel fuoco, con le mani alzate. C&rsquo;&egrave; anche un&rsquo;altra lettura. L&rsquo;Illuminismo tedesco si chiamava <em>Aufkl&auml;rung</em>, rischiaramento, e Kant lo riassumeva nel coraggio di servirsi della propria ragione. Una candela tenuta con la propria mano &egrave; un&rsquo;immagine onesta di questo coraggio. Nessuno te la regge, e se si spegne te ne accorgi per primo.",
                "Chi &egrave; partito alle quattro del mattino per una salita in Dolomiti conosce questa luce. La frontale illumina un cerchio di ghiaia e di neve dura, e tutto il resto &egrave; buio. Si va avanti lo stesso, un cerchio alla volta, finch&eacute; l&rsquo;alba rende inutile la lampada. Fanurio con la sua candela &egrave; il patrono di queste partenze.",
                f"Poi c&rsquo;&egrave; la parola <em>martire</em>. In greco <em>m&aacute;rtys</em> significa semplicemente testimone: chi ha visto qualcosa e lo racconta, anche quando costa. Tolta la morte violenta, resta un&rsquo;etica: tornare e raccontare con precisione ci&ograve; che si &egrave; visto. &Egrave; quello che cercano di fare le <a href=\"{FFFN}\">Fab&rsquo;s Friday Field Notes</a>.",
            ]),
            ("La Fanouropita: il dono che rompe il conto", [
                "La parte pi&ugrave; filosofica del culto di Fanurio &egrave; una torta. Chi chiede una grazia prepara la Fanouropita, la fa benedire e poi la distribuisce: a parenti, amici, poveri. A chi la mangia chiede una preghiera per la madre del santo.",
                "La leggenda dice che quella madre era una donna avara, che in vita non volle mai fare l&rsquo;elemosina. Fanurio, pur santo, non riusc&igrave; a salvarla da solo, e per questo chiede aiuto a chiunque riceva una sua grazia. La struttura &egrave; sorprendente. Chi ritrova qualcosa salda il debito donando ad altri, e il beneficio va a una persona che non aveva mai donato niente.",
                "Nel <em>Saggio sul dono</em> del 1925 Marcel Mauss mostr&ograve; che nelle societ&agrave; tradizionali il dono crea un obbligo: dare, ricevere, ricambiare. La Fanouropita sposta il ricambio. Si passa ad altri, e l&rsquo;ultimo destinatario &egrave; proprio chi aveva interrotto la catena. &Egrave; un&rsquo;idea di grazia che anche un ateo pu&ograve; sottoscrivere: la generosit&agrave; conta soprattutto verso chi non se l&rsquo;&egrave; guadagnata.",
                "Anche la ricetta dice qualcosa. Niente uova, niente burro, niente latte: &egrave; una torta di quaresima, fatta con farina, olio, zucchero, succo d&rsquo;arancia e spezie che tutti hanno in casa. Si conserva, si taglia bene, viaggia in uno zaino. Sembra pensata per finire in un rifugio, o sul cofano di una macchina a fine giornata.",
            ]),
            ("Il soldato e il rotolo", [
                "Fanurio &egrave; dipinto come un giovane soldato romano, di un tipo strano. La sua storia, come la raccontano le dodici scene, &egrave; quella di uno che rifiuta un ordine. Davanti al magistrato non rinnega ci&ograve; in cui crede. Ha la disciplina del militare senza l&rsquo;obbedienza cieca.",
                "In montagna servono entrambe. La disciplina: controllare l&rsquo;attrezzatura, rispettare gli orari, aspettare al bivio chi &egrave; rimasto indietro. E la capacit&agrave; di dire no: alla cima quando il tempo gira, alla traccia di tutti quando la neve non tiene, al ritmo del gruppo quando il corpo dice altro. Fanurio resta fedele a se stesso dentro una struttura.",
                "Il mantello rosso &egrave; quello che si vede da lontano. Su un ghiacciaio o in un bosco d&rsquo;inverno, il rosso &egrave; il colore di chi vuole essere ritrovato.",
                "Nella mano sinistra tiene un rotolo. Nelle icone ortodosse il rotolo di solito porta un testo: una profezia, un versetto. Sul suo la tradizione non ha lasciato nulla da scrivere. Lo leggiamo come un rotolo ancora da scrivere. Ogni uscita aggiunge una riga, e la storia si capisce solo dopo, come fece il vescovo Nilo con l&rsquo;icona.",
            ]),
            ("Fanurio per Fab Rides", [
                "Fab Rides sta cambiando forma. Il gruppo resta, e ci sar&agrave; pi&ugrave; spazio per l&rsquo;esplorazione individuale. Fanurio d&agrave; a questo passaggio una forma chiara: si va da soli a cercare, si torna e si condivide ci&ograve; che si &egrave; trovato. &Egrave; la logica della Fanouropita. La grazia &egrave; personale, e la torta &egrave; per tutti.",
                "In <em>A Field Guide to Getting Lost</em> Rebecca Solnit riprende un&rsquo;idea di Walter Benjamin: perdersi bene &egrave; un&rsquo;arte che si impara. Chi non lascia mai il sentiero noto non trova niente. Fanurio &egrave; il santo di chi perde, cerca e torna.",
                "Ne seguono quattro principi:",
                "<ol class=\"list\">"
                "<li><strong>Far apparire.</strong> Chi guida un&rsquo;uscita rende visibili le capacit&agrave; degli altri. La prima cima con le pelli &egrave; una scoperta per chi la vive.</li>"
                "<li><strong>La luce in mano propria.</strong> Ognuno porta la sua frontale e prende le sue decisioni. Il gruppo &egrave; una rete di candele.</li>"
                "<li><strong>Nessuno resta smarrito.</strong> L&rsquo;esplorazione individuale funziona solo se c&rsquo;&egrave; un punto in cui ci si ritrova: il bivio dove si aspetta, il rifugio, il parcheggio.</li>"
                "<li><strong>Ci&ograve; che trovi, lo condividi.</strong> Un posto scoperto da soli, una linea nuova, un pensiero maturato in salita: tornano al gruppo come una fetta di torta, anche per chi quel giorno non c&rsquo;era.</li>"
                "</ol>",
                "C&rsquo;&egrave; anche una geografia in tutto questo. Il culto di Fanurio nasce a Rodi, nel Dodecaneso, e da l&igrave; passa a Creta e al resto della Grecia. Io l&rsquo;ho incontrato a Karpathos, l&rsquo;isola vicina, ed &egrave; a <a href=\"trip-karpathos-2027-it.html\">Karpathos</a> che andremo nel 2027.",
            ]),
            ("Obiezioni", [
                "Un&rsquo;icona laica presa da una fede viva corre due rischi: offendere chi crede e scivolare nel folklore da cartolina. Vanno nominati entrambi.",
                "Il primo rischio &egrave; reale. In Grecia e a Cipro migliaia di persone preparano la Fanouropita sul serio, con una preghiera vera. Fab Rides prende in prestito una forma da quella pratica e non ha alcuna intenzione di prendere in giro una fede. In pratica: nessuna copia dell&rsquo;icona ortodossa su magliette o loghi. Se un giorno useremo un segno, sar&agrave; nostro, ispirato alla candela, al rosso e al rotolo.",
                "Il secondo &egrave; pi&ugrave; sottile. In <em>Religion for Atheists</em> Alain de Botton ha proposto ai non credenti di adottare riti e pratiche religiose. Molti critici gli hanno risposto che un rito senza credenza diventa decorazione. L&rsquo;obiezione &egrave; seria. Un rito laico regge solo se fa qualcosa: se la torta viene davvero condivisa e se al bivio si aspetta davvero.",
                "Infine una storia cipriota che tiene tutti con i piedi per terra. Vicino a una cappella di San Fanurio, sulla costa nord di Cipro, ci sono ossa fossili di ippopotami nani. Per secoli gli abitanti le hanno credute reliquie del santo e le hanno macinate per farne bevande curative. Nel 1972 i paleontologi hanno chiamato quella specie <em>Phanourios minutus</em>. Il santo della rivelazione ha finito per dare il nome a un ippopotamo. Spesso troviamo ci&ograve; che stavamo gi&agrave; cercando: vale per i devoti, e vale per chi costruisce un&rsquo;icona laica.",
            ]),
            ("Tre idee da provare", [
                "Sono idee, ancora da mettere in calendario. Diteci cosa ne pensate.",
                "<ul class=\"list\">"
                "<li><strong>Il 27 agosto</strong>, festa del santo: un&rsquo;uscita di fine estate in cui al mattino ognuno va per conto suo e al pomeriggio ci si ritrova.</li>"
                "<li><strong>Una Fanouropita</strong> quando qualcuno trova qualcosa: la prima cima, una linea nuova, un posto scoperto da solo. Chi ha trovato porta la torta.</li>"
                "<li><strong>Una domanda fissa nelle Field Notes</strong>: cosa hai ritrovato questa settimana? Un oggetto, un&rsquo;abitudine, un&rsquo;idea persa per strada.</li>"
                "</ul>",
                "Non serve credere che Fanurio esista. La sua domanda, <em>fammi ritrovare</em>, &egrave; la stessa che ci porta fuori di casa alle quattro del mattino.",
            ]),
        ])) \
        + section(sources("Fonti", [
            "OrthodoxWiki, &ldquo;Phanourios&rdquo;: la scoperta dell&rsquo;icona a Rodi e la festa del 27 agosto.",
            "Comune di Rodi, la chiesa di Agios Fanourios nella citt&agrave; medievale: il culto che passa da Rodi a Creta.",
            "Pemptousia, &ldquo;Saint Martyr Fanourios&rdquo;, e Greek City Times, &ldquo;Saint Fanourios&rdquo; (27 agosto 2024): il vescovo Nilo e le dodici scene.",
            "Wikipedia, &ldquo;Phanourios the Newly Revealed&rdquo;: la cappella di Cipro e <em>Phanourios minutus</em>.",
            "Ludwig Feuerbach, <em>L&rsquo;essenza del cristianesimo</em> (1841); Marcel Mauss, <em>Saggio sul dono</em> (1925); Rebecca Solnit, <em>A Field Guide to Getting Lost</em> (2005); Alain de Botton, <em>Religion for Atheists</em> (2012).",
        ])) \
        + section(f"""<div class="callout"><h3>Aiutaci a migliorare questa pagina</h3>
<p>Una correzione, una fonte, la ricetta di famiglia della Fanouropita, un&rsquo;idea migliore per un rito: tutto &egrave; benvenuto.</p>
<div class="btn-row"><a class="btn" href="mailto:{EMAIL}?subject={subject}">Scrivi a Fab &rarr;</a><a class="btn ghost" href="join-it.html">Unisciti a noi</a></div></div>""")

    en = {"san-fanurio.html": ("San Fanurio | Fab Rides",
                               "A secular reading of Agios Fanourios, the Orthodox saint of things found, and why Fab Rides keeps him close. A first version, open to feedback.",
                               en_body)}
    it = {"san-fanurio-it.html": ("San Fanurio | Fab Rides",
                                  "Una lettura laica di San Fanurio, il santo ortodosso di ci&ograve; che si ritrova, e perch&eacute; Fab Rides lo tiene vicino. Una prima versione, aperta ai commenti.",
                                  it_body)}
    return en, it
