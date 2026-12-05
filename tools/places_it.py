"""Italian version of the place pages (tools/places.py). Same keys; tools/build.py writes site/place-<slug>-it.html.
The English pages are the main version: when an English place changes, update its Italian twin here too."""
from places import ORTESIDA, PARTHIAN_FIRST_VISIT, W2W_OFFICIAL

PLACES_IT = {
    "qecp": {
        "name": "Queen Elizabeth Country Park",
        "tagline": "I nostri sentieri di casa, ai margini dei South Downs.",
        "facts": [
            ("Dove", "East Hampshire, lungo la A3 vicino a Horndean, nel South Downs National Park"),
            ("Cosa facciamo", "Mountain bike"),
            ("Quando", "Il venerd&igrave; mattina e le uscite in famiglia della domenica, tutto l&rsquo;anno"),
            ("Da Winchester", "Circa 40 minuti in auto"),
        ],
        "sections": [
            ("Com&rsquo;&egrave;", [
                "Faggete e colline di gesso, con Butser Hill che si alza dall&rsquo;altra parte della A3. "
                "I sentieri corrono tra gli alberi, quindi si pedala bene anche quando sulle colline aperte soffia la burrasca.",
                "C&rsquo;&egrave; qualcosa per ogni rider, dai blu scorrevoli alle discese rosse pi&ugrave; ripide, "
                "e un pump track che non saltiamo mai.",
            ]),
            ("Come lo pedaliamo", [
                "Scegliamo i sentieri in base a chi c&rsquo;&egrave; quel giorno: di solito un blu e un rosso, e sempre il pump track. "
                "Quando il gruppo se la sente, andiamo oltre i sentieri segnati, sul lato nord. "
                "Trovi la maggior parte dei nostri segmenti su Trailforks.",
                "Di solito ci troviamo al parcheggio principale. Certi giorni partiamo invece da Buriton o dal Red Lion di Chalton, "
                "cos&igrave; i pub migliori restano vicini all&rsquo;arrivo. Il programma si conferma ogni settimana nel gruppo Signal.",
            ]),
            ("Buono a sapersi", [
                "Il nostro consiglio: quando conosci i giri segnati, chiedici dei sentieri a nord del percorso rosso.",
                "Il parcheggio &egrave; a pagamento, con un centro visitatori e un caff&egrave; accanto al parcheggio principale. "
                "Il gesso diventa scivoloso dopo la pioggia: da ottobre ad aprile aspettati fango e porta uno strato in pi&ugrave;.",
            ]),
        ],
    },
    "surrey-hills": {
        "name": "Surrey Hills",
        "tagline": "Le uscite del sabato sul miglior singletrack del sud-est inglese.",
        "facts": [
            ("Dove", "Surrey Hills National Landscape, con partenza da Peaslake"),
            ("Cosa facciamo", "Mountain bike"),
            ("Quando", "Il sabato, tutto l&rsquo;anno"),
            ("Da Winchester", "Circa un&rsquo;ora e mezza in auto. Condividiamo le macchine."),
        ],
        "sections": [
            ("Com&rsquo;&egrave;", [
                "Singletrack sabbioso e pieno di radici tra pini e betulle, sulle colline di arenaria a sud di Guildford. "
                "Il terreno drena in fretta, quindi resta pedalabile quando il gesso dell&rsquo;Hampshire &egrave; diventato sapone.",
                "I sentieri sono tecnici e vari: salite brevi e secche, poi lunghe discese che premiano la scelta della linea. "
                "Leith Hill, il punto pi&ugrave; alto del Surrey, non &egrave; mai lontana.",
            ]),
            ("Come lo pedaliamo", [
                "Di solito partiamo da Peaslake, il paese nel cuore dei sentieri dell&rsquo;Hurtwood. "
                "Andiamo insieme in macchina da Winchester, pedaliamo qualche ora, ci raggruppiamo spesso e mangiamo prima di ripartire.",
                "Caff&egrave; e pub cambiano, quindi cambia anche la nostra sosta dopo il giro. Ne hai uno preferito? Dimmelo.",
            ]),
            ("Buono a sapersi", [
                "L&rsquo;Hurtwood &egrave; curato dai Friends of the Hurtwood, una piccola associazione che mantiene sentieri, parcheggi "
                "e accesso pubblico con un solo ranger a tempo pieno e le donazioni. Noi non li sosteniamo ancora. "
                "Se ci pedali spesso, meritano davvero una donazione.",
                "Nel fine settimana Peaslake si riempie. Arrivare presto rende pi&ugrave; facile parcheggiare.",
            ]),
        ],
    },
    "winchester": {
        "name": "Winchester",
        "tagline": "Dove partono quasi tutti i nostri giri, e dove la conversazione continua.",
        "facts": [
            ("Dove", "Winchester, Hampshire, all&rsquo;estremit&agrave; occidentale dei South Downs"),
            ("Cosa facciamo", "Giri di allenamento in bici durante la settimana"),
            ("Quando", "Il marted&igrave; o il venerd&igrave;, quando annunciati"),
            ("Punto d&rsquo;incontro", "The Battery a Oliver&rsquo;s Battery, oppure Fab&rsquo;s Cave"),
        ],
        "sections": [
            ("Com&rsquo;&egrave;", [
                "Winchester sta dove le colline di gesso incontrano la valle dell&rsquo;Itchen. Da qui parte la South Downs Way, "
                "che corre per cento miglia verso est, quindi si pedala bene appena fuori citt&agrave;.",
                "West Wood &egrave; il giro che facciamo pi&ugrave; spesso. Breve, vario e vicino a casa, ci sta prima del lavoro.",
            ]),
            ("Come lo pedaliamo", [
                "Ci troviamo al Battery di Oliver&rsquo;s Battery, oppure da Fab&rsquo;s Cave. "
                "Le uscite locali sono rapide e senza fronzoli: un&rsquo;ora o due, terreno misto, a casa in tempo per la giornata. "
                "Sono un buon primo giro con noi.",
            ]),
            ("Buono a sapersi", [
                "Le bridleway intorno a Winchester sono condivise con escursionisti e cavalli. Rallentiamo, salutiamo e diamo la precedenza.",
            ]),
        ],
    },
    "portland": {
        "name": "Portland",
        "tagline": "Arrampicata sportiva sul calcare del Dorset, con il mare sotto.",
        "facts": [
            ("Dove", "Isle of Portland, Dorset, sulla Jurassic Coast"),
            ("Cosa facciamo", "Arrampicata sportiva"),
            ("Gradi tipici", "Dal 6a al 7a"),
            ("Da Winchester", "Circa un&rsquo;ora e mezza in auto"),
        ],
        "sections": [
            ("Com&rsquo;&egrave;", [
                "Portland &egrave; un blocco di calcare legato alla terraferma da Chesil Beach. La pietra con cui &egrave; stata costruita "
                "la cattedrale di St Paul oggi ci regala falesie sul mare e vecchie cave piene di vie spittate.",
                "Ci sono vie di ogni grado, un cielo enorme e un mare che cambia l&rsquo;umore della giornata.",
            ]),
            ("Come la arrampichiamo", [
                "Andiamo in piccolo gruppo e scegliamo un settore adatto alle condizioni e a chi arrampica. "
                "Oggi la maggior parte delle nostre vie sta tra il 6a e il 7a, scelte in base a chi si presenta.",
                "Chi ha iniziato da poco &egrave; benvenuto. Vieni con il gruppo, arrampica da secondo e in moulinette "
                "mentre prendi fiducia.",
            ]),
            ("Cosa portare", [
                "Porta imbrago, casco e scarpette tuoi; il resto del materiale lo condividiamo. "
                "Nelle nostre giornate all&rsquo;aperto il casco &egrave; obbligatorio: falesie sul mare e vecchie cave scaricano sassi.",
            ]),
            ("Buono a sapersi", [
                "&Egrave; un posto esposto: sole, vento e salsedine contano. I settori sul mare dipendono da marea e mareggiata.",
                "Alcune zone hanno accordi di accesso o divieti stagionali. Prima di andare controlliamo il BMC Regional Access Database.",
            ]),
        ],
    },
    "swanage": {
        "name": "Swanage",
        "tagline": "Le falesie sul mare di Purbeck, trad e sportiva, e una classica giornata nel Dorset.",
        "facts": [
            ("Dove", "Isle of Purbeck, Dorset, sulla Jurassic Coast"),
            ("Cosa facciamo", "Arrampicata trad e sportiva"),
            ("Per chi", "Principianti e arrampicatori esperti"),
            ("Da Winchester", "Circa un&rsquo;ora e mezza in auto, di pi&ugrave; nei weekend d&rsquo;estate"),
        ],
        "sections": [
            ("Com&rsquo;&egrave;", [
                "Lunghe falesie di calcare cadono dritte nel mare intorno a Durlston Head, appena a sud di Swanage. "
                "Molte vie partono alla base di una calata in corda doppia, appena sopra le onde.",
                "&Egrave; impegnativo e bellissimo. Una bella giornata qui ti resta dentro a lungo.",
            ]),
            ("Come la arrampichiamo", [
                "Qui facciamo sia trad sia sportiva, a seconda della giornata e del gruppo, ed &egrave; un buon posto "
                "per muovere i primi passi sulla roccia di Purbeck.",
                "A Swanage abbiamo organizzato giornate introduttive di trad e sportiva. Fab &egrave; Mountain Leader qualificato, "
                "con decenni di arrampicata sulle Alpi e nel Regno Unito, e sta lavorando per il brevetto di Rock Climbing Instructor. "
                "Non &egrave; ancora istruttore di arrampicata qualificato, quindi queste giornate sono informali: arrampichiamo insieme, "
                "condividiamo quello che sappiamo, e lui intanto affina il suo modo di insegnare.",
                "Le giornate si organizzano in base a meteo e marea, e scegliamo le vie adatte al gruppo. "
                "Nelle nostre giornate all&rsquo;aperto il casco &egrave; obbligatorio.",
            ]),
            ("Buono a sapersi", [
                "Marea, mareggiata e roccia bagnata decidono cosa si pu&ograve; fare. Controlliamo il meteo la sera prima e di nuovo la mattina.",
                "Su alcune parti di queste falesie nidificano uccelli marini, e certi settori sono chiusi nel periodo della cova. "
                "Prima di ogni visita controlliamo il BMC Regional Access Database.",
            ]),
        ],
    },
    "parthian-southampton": {
        "name": "Parthian Southampton",
        "tagline": "Arrampicata indoor tre sere a settimana, con qualunque tempo.",
        "facts": [
            ("Dove", "Parthian Climbing, Southampton"),
            ("Cosa facciamo", "Arrampicata indoor e boulder"),
            ("Quando", "Luned&igrave;, mercoled&igrave; e venerd&igrave; sera"),
            ("Per chi", "Tutti i livelli, compreso chi inizia"),
        ],
        "sections": [
            ("Com&rsquo;&egrave;", [
                "Pareti con vie gradate, al coperto. &Egrave; dove manteniamo forza e tecnica durante l&rsquo;inverno, "
                "e dove la maggior parte di chi inizia con noi muove i primi passi prima di andare all&rsquo;aperto.",
            ]),
            ("Come arrampichiamo qui", [
                "Le nostre sessioni fisse sono il luned&igrave;, il mercoled&igrave; e il venerd&igrave; sera. Sono tranquille: "
                "ci scaldiamo insieme, scegliamo blocchi o vie da provare e ci scambiamo i consigli.",
            ]),
            ("Prima della prima visita", [
                "Parthian chiede a ogni nuovo arrampicatore di registrarsi prima della prima visita. Per il boulder "
                "c&rsquo;&egrave; un breve video introduttivo da guardare; per l&rsquo;arrampicata con la corda organizzano sessioni Adult Intro. "
                f'Leggi la loro <a href="{PARTHIAN_FIRST_VISIT}">pagina First Visit</a> prima di venire. '
                "Le scarpette si possono noleggiare in palestra.",
            ]),
        ],
    },
    "valtellina": {
        "name": "Valtellina",
        "tagline": "La nostra base alpina: mountain bike, tre tipi di roccia e giornate lunghe da Pasqua a ottobre.",
        "facts": [
            ("Dove", "Lombardia: la valle dell&rsquo;Adda, dal Lago di Como fino a Bormio"),
            ("Cosa facciamo", "Mountain bike; arrampicata su granito, Verrucano e calcare"),
            ("Quando", "Viaggi da Pasqua a ottobre"),
            ("Come arrivare", "Volo su Milano o Bergamo, poi circa due ore in auto"),
        ],
        "sections": [
            ("Com&rsquo;&egrave;", [
                "La Valtellina corre verso est dalla punta del Lago di Como fino all&rsquo;alta montagna. Il versante al sole &egrave; "
                "tutto a terrazzamenti di vigneti; quello in ombra &egrave; bosco, pascolo e valli laterali che salgono in fretta.",
                "Ci sono pi&ugrave; di cinquanta percorsi in mountain bike nella valle e sulle cime intorno, dalle vecchie mulattiere "
                "alle vere discese alpine.",
            ]),
            ("Tre tipi di roccia", [
                "La Val di Mello, a pochi minuti d&rsquo;auto risalendo la Val Masino, &egrave; una riserva naturale di placche di granito, "
                "massi e acqua limpida: aderenza, fessure e grandi pareti.",
                "La Valgerola ha qualcosa di pi&ugrave; raro: il Verrucano Lombardo, un conglomerato rosso porpora che in Inghilterra non trovi.",
                'E gi&ugrave; al <a href="place-lake-como-it.html">Lago di Como</a>, calcare e vie lunghe sopra Lecco.',
            ]),
            ("Dove dormire", [
                "Stai vicino alla base di Fab a Sacco, in Valgerola. Di solito consigliamo "
                f'l&rsquo;<a href="{ORTESIDA}">Agriturismo Ortesida</a>, vicino a Morbegno. '
                "Presto ci sar&agrave; anche la casa di un amico a Dossa: dettagli in arrivo.",
            ]),
            ("Come la viviamo", [
                "La nostra stagione in Valtellina va da Pasqua a ottobre. I viaggi alternano giornate in bici e in falesia, "
                "con serate che scorrono lente.",
                'Su quei terrazzamenti cresce il Nebbiolo dei vini della valle. Assaggiali con '
                '<a href="https://fab-wines.co.uk">Fab Wines</a>.',
            ]),
        ],
    },
    "valtellina-ski-touring": {
        "name": "Scialpinismo in Valtellina",
        "tagline": "Valli tranquille, niente code, e curve che ti sei guadagnato.",
        "facts": [
            ("Dove", "Valgerola, Val Tartano, Valle Spluga (Italia) e il Passo del Maloja (Svizzera)"),
            ("Cosa facciamo", "Scialpinismo, pi&ugrave; giornate in pista a Pescegallo, Madesimo e Chiesa in Valmalenco"),
            ("Quando", "Viaggi a febbraio e marzo 2027"),
            ("Per chi", "Scialpinisti di livello intermedio sicuri, con l&rsquo;attrezzatura completa. Non per principianti."),
        ],
        "sections": [
            ("Com&rsquo;&egrave;", [
                "Lontano dai grandi comprensori, le valli laterali della bassa Valtellina e delle Orobie d&rsquo;inverno sono spazi aperti. "
                "Sali con le pelli tra larici e pascoli, ti godi il silenzio in cima e scegli la tua linea in discesa.",
                "Pi&ugrave; a nord, la Valle Spluga e il Passo del Maloja in testa alla Val Bregaglia aggiungono terreno alto e innevato "
                "a poca distanza in auto.",
            ]),
            ("Come facciamo scialpinismo", [
                "Gruppi piccoli, partenze presto e un programma che si piega alla neve. Febbraio &egrave; per le giornate di pieno inverno; "
                "marzo per gite pi&ugrave; lunghe, con una giornata in parete a Lecco. Per le giornate in pista andiamo a Pescegallo, Madesimo "
                "o Chiesa in Valmalenco.",
                "Lo scialpinismo con noi &egrave; per scialpinisti di livello intermedio sicuri, con la loro attrezzatura completa. Non &egrave; per principianti.",
            ]),
            ("Guide, e la tua responsabilit&agrave;", [
                "Vuoi una guida? Ti mettiamo in contatto con guide alpine qualificate: la nostra prima scelta &egrave; Stefano Pizzagalli, "
                "e conosciamo le altre brave della valle. Quando andiamo in cinque o pi&ugrave;, o l&rsquo;obiettivo lo richiede, "
                "guida una guida locale e la tariffa la dividiamo in modo trasparente.",
                "Oppure vieni con noi come parte di un gruppo di amici esperti. Non siamo guide alpine, e le nostre gite "
                "non sono accompagnate n&eacute; insegnate. Decidi tu se la gita, la neve e il terreno fanno per te, "
                "puoi tornare indietro in qualsiasi momento, e sei responsabile della tua sicurezza.",
                "Porti la tua attrezzatura da autosoccorso in valanga e sai usarla, e hai un&rsquo;assicurazione che copre lo scialpinismo "
                "e il soccorso in montagna all&rsquo;estero. Possiamo chiederti di non unirti a una gita, o al gruppo di una giornata, che non fa per te.",
            ]),
            ("Sicurezza", [
                "Leggiamo il bollettino valanghe ogni giorno e scegliamo il percorso di conseguenza. Ci esercitiamo insieme nella ricerca con l&rsquo;ARTVA. "
                "Tutti portano l&rsquo;attrezzatura completa ed efficiente: ARTVA, sonda, pala e pelli.",
            ]),
        ],
    },
    "lake-como": {
        "name": "Lago di Como",
        "tagline": "Vie lunghe su calcare, il Sentiero del Viandante e lunghi pranzi sopra il lago.",
        "facts": [
            ("Dove", "Lombardia: Lecco e la sponda orientale del lago"),
            ("Cosa facciamo", "Arrampicata su calcare e vie lunghe, escursionismo"),
            ("Quando", "Tutto l&rsquo;anno: Galbiate e Piani d&rsquo;Erna d&rsquo;inverno, Versasio e Nibbio d&rsquo;estate"),
            ("Come arrivare", "Circa un&rsquo;ora da Milano"),
        ],
        "sections": [
            ("Com&rsquo;&egrave;", [
                "Montagne di calcare ripide che salgono dritte dall&rsquo;acqua profonda. Il Sentiero del Viandante "
                "segue la sponda orientale sulle antiche vie commerciali, da Abbadia Lariana a Colico.",
            ]),
            ("Lecco", [
                "Lecco &egrave; una citt&agrave; di arrampicatori con una lunga tradizione, e il suo calcare &egrave; dove facciamo le vie lunghe. "
                "Oggi ci concentriamo su Galbiate e Piani d&rsquo;Erna d&rsquo;inverno, Versasio e Nibbio d&rsquo;estate.",
            ]),
            ("Come lo viviamo", [
                "Una tappa del Viandante, una giornata di arrampicata intorno a Lecco, o una bella camminata che finisce in un ristorante "
                "sopra Dervio, Bellano o Varenna. Le giornate sul Lago di Como si incastrano bene in un viaggio in Valtellina.",
            ]),
        ],
    },
    "dolomites": {
        "name": "Dolomiti",
        "tagline": "Dove le avventure crescono di scala.",
        "facts": [
            ("Dove", "Nord-est d&rsquo;Italia: Pale di San Martino, Tre Cime di Lavaredo e dintorni"),
            ("Cosa facciamo", "Vie lunghe, enduro in bici, sci"),
            ("Quando", "Ogni anno, da maggio a luglio"),
            ("Come arrivare", "Volo su Venezia o Verona, poi due o tre ore in auto"),
        ],
        "sections": [
            ("Com&rsquo;&egrave;", [
                "Pareti chiare di dolomia che si alzano da prati verdi, un paesaggio Patrimonio dell&rsquo;Umanit&agrave; UNESCO. "
                "Le Pale di San Martino sopra San Martino di Castrozza e le tre torri delle Tre Cime di Lavaredo "
                "sono tra le montagne pi&ugrave; riconoscibili delle Alpi.",
            ]),
            ("Come arrampichiamo qui", [
                "Le giornate di vie lunghe sono un lavoro di gruppo, e solo dopo aver arrampicato insieme e conosciuto le capacit&agrave; di ognuno. "
                "Di solito per queste giornate non ingaggiamo guide, a meno che non vengano come amici.",
            ]),
            ("Meteo", [
                "Cerchiamo di essere fuori dai tratti esposti dal primo pomeriggio fino alle cinque circa, quando tendono a formarsi i temporali. "
                "Teniamo d&rsquo;occhio temperatura e pressione durante la giornata, ed evitiamo di scendere per vie ferrate "
                "quando potrebbe arrivare un temporale.",
            ]),
        ],
    },
    "bormio": {
        "name": "Bormio",
        "tagline": "Grande dislivello, un borgo storico e la nostra base principale sulle piste.",
        "facts": [
            ("Dove", "Alta Valtellina, Lombardia, ai margini del Parco Nazionale dello Stelvio"),
            ("Cosa facciamo", "Sci in pista, fuoripista quando le condizioni lo permettono, scialpinismo"),
            ("Quando", "Giornate in pista durante i viaggi invernali"),
            ("Per chi", "Almeno sicuri sulle piste rosse"),
        ],
        "sections": [
            ("Com&rsquo;&egrave;", [
                "Un borgo antico di pietra e affreschi sotto una montagna lunga e ripida. La pista Stelvio &egrave; una delle grandi "
                "discese del circo bianco, e nel 2026 Bormio ha ospitato le gare maschili di sci alpino e le prime gare olimpiche di scialpinismo.",
            ]),
            ("Come lo viviamo", [
                "Bormio &egrave; la nostra base principale sulle piste durante i viaggi invernali. Sciamo in gruppo, ci fermiamo per un vero pranzo in quota, "
                "e ci dividiamo in gruppi pi&ugrave; piccoli quando la neve invita.",
                "Quando le gambe lo chiedono, finiamo in acqua calda: i Bagni Vecchi, i Bagni Nuovi, o una sorgente termale naturale "
                "nascosta in una valle vicina che riveliamo solo durante il viaggio.",
            ]),
        ],
    },
    "livigno": {
        "name": "Livigno",
        "tagline": "In alto, freddo e con neve sicura, e in bici quando la neve se ne va.",
        "facts": [
            ("Dove", "Un&rsquo;alta valle delle Alpi lombarde, vicino al confine svizzero"),
            ("Cosa facciamo", "Sci fuoripista e in pista; mountain bike d&rsquo;estate"),
            ("Quando", "Gite in giornata dalla Valtellina"),
            ("Per chi", "Sciatori di livello intermedio e avanzato"),
        ],
        "sections": [
            ("Com&rsquo;&egrave;", [
                "Livigno sta intorno ai 1.800 metri, quindi la neve arriva presto e resta a lungo. "
                "Ha ospitato le gare di freestyle e snowboard delle Olimpiadi invernali 2026.",
            ]),
            ("Come lo viviamo", [
                "Tanto fuoripista, belle giornate in pista quando il gruppo le vuole, e mountain bike quando la neve se n&rsquo;&egrave; andata.",
            ]),
        ],
    },
    "valle-dei-forni": {
        "name": "Valle dei Forni",
        "tagline": "Parte del miglior scialpinismo d&rsquo;Europa, sopra Santa Caterina.",
        "facts": [
            ("Dove", "Valfurva, Alta Valtellina, nel Parco Nazionale dello Stelvio"),
            ("Cosa facciamo", "Scialpinismo"),
            ("Quando", "Durante i viaggi invernali"),
            ("Per chi", "Scialpinisti sicuri con l&rsquo;attrezzatura completa"),
        ],
        "sections": [
            ("Com&rsquo;&egrave;", [
                "Sopra Santa Caterina finisce la strada e la Valle dei Forni si apre verso i ghiacciai del gruppo Ortles-Cevedale. "
                "Qui ci sono alcuni dei migliori itinerari di scialpinismo d&rsquo;Europa. &Egrave; questo che ci porta qui.",
            ]),
            ("Come facciamo scialpinismo qui", [
                'Stesse regole di tutto il nostro <a href="place-valtellina-ski-touring-it.html">scialpinismo</a>: attrezzatura completa, '
                "prima il bollettino valanghe, e ognuno decide per s&eacute;.",
            ]),
        ],
    },
    "wines2whales": {
        "name": "Wines2Whales, Sudafrica",
        "tagline": "Tre giorni di mountain bike dalle Winelands alla costa.",
        "facts": [
            ("Dove", "Western Cape, Sudafrica: dalle Winelands vicino a Somerset West fino a Hermanus"),
            ("Cosa facciamo", "Gara a tappe in mountain bike, a squadre di due"),
            ("Quando", "L&rsquo;abbiamo corsa nel 2025"),
            ("Per chi", "Rider pronti a tre lunghe giornate in sella"),
        ],
        "sections": [
            ("Com&rsquo;&egrave;", [
                "La Wines2Whales attraversa le montagne del Western Cape tra vigneti, fynbos e foreste, "
                "e arriva a Hermanus, famosa per le sue balene.",
                "Gli organizzatori, la cultura e le persone sono stati eccezionali.",
            ]),
            ("E adesso", [
                "Tornarci &egrave; un sogno, questa volta per l&rsquo;&ldquo;altra&rdquo; gara, quella grande. Servono mesi di "
                "preparazione, quindi ecco cosa abbiamo imparato finora.",
                "<strong>Costruisci presto la base.</strong> Uscite lunghe e regolari durante l&rsquo;inverno, poi giornate consecutive "
                "perch&eacute; il corpo impari a recuperare in una notte.",
                "<strong>Allenati con il tuo compagno.</strong> Si corre in squadra da due: impara il ritmo dell&rsquo;altro, "
                "quando spingere e quando aspettare.",
                "<strong>Pedala sui sentieri tecnici con le gambe stanche.</strong> Le discese pi&ugrave; dure arrivano spesso a fine giornata.",
                "<strong>Esercitati a mangiare in bici.</strong> Poco e spesso, con il cibo che userai in gara.",
                "<strong>Metti a punto la bici.</strong> Un tagliando completo con largo anticipo, gomme di cui ti fidi e ricambi che sai montare.",
                "Se ti sembra la tua sfida, comincia a pedalare con noi adesso e diccelo.",
                f'Dettagli della gara: <a href="{W2W_OFFICIAL}">sito ufficiale Wines2Whales</a>.',
            ]),
        ],
    },
}

# Card names on the Italian pages that link to a place page.
LINKS_IT = {
    "Queen Elizabeth Country Park": "qecp",
    "Surrey Hills": "surrey-hills",
    "Winchester": "winchester",
    "Valtellina, Alpi": "valtellina",
    "Valtellina e Val di Mello": "valtellina",
    "Portland": "portland",
    "Swanage": "swanage",
    "Parthian Southampton": "parthian-southampton",
    "Valgerola / Val Tartano / Spluga / Maloja": "valtellina-ski-touring",
    "Scialpinismo fuoripista": "valtellina-ski-touring",
    "Lago di Como": "lake-como",
    "Dolomiti": "dolomites",
    "Bormio": "bormio",
    "Livigno": "livigno",
    "Valle dei Forni": "valle-dei-forni",
}
