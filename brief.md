# RIVIERA — Magazine Brief for Claude Code

Lue tämä koko tiedosto ennen kuin aloitat. Se sisältää kaiken mitä tarvitset.

Tärkeä huomio, suorita kuitenkin antamani skillin mukainen ideointi tämän pohjalta. Älä takerru annetuihin otsikoihin, pidä ne referenssiä, mutta tarina grace kellystä kiinnostaa paljon. Matkareitti ja kohteet ovat jo hyvät mutta jos keksit lisättävää tai tai parannettavaa niin ideat otetaan mieluusti vastaan. Kysy aina kun epäselvää

---

## PROMPT (kopioi tämä Claude Codeen)

Rakenna RIVIERA-niminen matkalehti, ~14-18 sivua, A4-pysty + A3-aukeamat,
HTML-tiedostona johon generoit lopuksi PDF:n Playwrightilla (tai weasyprintillä).

Lue ensin kokonaan tiedosto RIVIERA_BRIEF.md tästä kansiosta — se sisältää
koko sisällön (paikat, proosatekstit, address book, soundtrack), design-
päätökset (typografia, väripaletti, taittokielet) ja tekniset vaatimukset.

Tämä on personoitu lehti kolmelle ystävälle (Nina, Nita, Esko) heidän
4 päivän Riviera-road tripilleen 6.-9. toukokuuta 2026. Rekisteri on
Vogue / Condé Nast Traveller -tasoa: glossy, kulturoitu, hienostunut.
Mutta lehti on suomeksi, ranska/italia vain paikkojen niminä. Esko on
"le pilote", Nina "la navigatrice", Nita "la DJ".

Kuvat: lataa oikeat valokuvat Wikimedia Commonsista tai Unsplashista
(virallinen API jos käytettävissä, muuten suorat tiedosto-URL:t).
ÄLÄ käytä source.unsplash.com — se palvelu on lopetettu. Lataa kuvat
paikalliseen images/-kansioon ja viittaa relatiivisesti, tai upota base64
HTML:ään. Joka aukeamalla pitää olla oikea, latautuva valokuva oikeasta
paikasta.

Iteroi: rakenna, generoi PDF, avaa, katso, korjaa, generoi uudelleen.
Älä toimita ennen kuin lehti näyttää oikeasti hyvältä magazine-tasoisena.

Käytä frontend-design -skilliä jos sellainen on saatavilla. Ja tutki
oikeat lehtitaitot (Vogue, Condé Nast Traveller, T Magazine, Cereal,
Kinfolk) referenssinä — tämä ei saa näyttää geneeriseltä HTML-luonnokselta,
vaan oikealta lehdeltä.

Lopussa: kaverikuva (saat sen erikseen, tiedostonimi friends.jpg) menee
viimeiselle sivulle "Still going" -otsikolla, käsiteltynä lämpimäksi
seepiaksi tai mustavalkoiseksi, valkokehyksessä, hieman vinossa.
Tämä on lehden hellin sivu, anna sille ilmaa.

---

## CONTEXT — KOKO TARINA

### Matkan perustiedot

| | |
|---|---|
| **Päivämäärät** | keskiviikko 6. — lauantai 9. toukokuuta 2026 |
| **Porukka** | Nina, Nita, Esko — kolme 30-vuotiasta ystävää, sekainen |
| **Auto** | Mini Cooper Cabriolet, varattu |
| **Tukikohta** | Nizza, sama hotelli kaikki yöt (varattu) |
| **Lähtökaupunki** | Helsinki |

### Päivärakenne (lukittu, älä muuta)

| Päivä | Reitti | Sisältö |
|---|---|---|
| Ke 6.5. | Saapuminen → Nizza → Cagnes-sur-Mer → Nizza | Lounas Vieux Nice, iltapäivä Polygone Riviera (Primark, Zara, H&M), illallinen Nizzassa |
| To 7.5. | Nizza → Monaco → Sanremo → Nizza | Grande Corniche, lounas Monacossa, iltapäivä Sanremon vanhakaupungissa, illallinen Sanremossa, paluu Nizzaan |
| Pe 8.5. | Nizza → Cannes → Esterel → Saint-Tropez → Nizza | Lounas Cannesissa, Corniche d'Or Esterelin punaisten kallioiden kautta, iltapäivä ja illallinen Saint-Tropezissa, paluu Nizzaan |
| La 9.5. | Nizza → Helsinki | Aamu Nizzassa, lähtö |

### Rajoitukset

- EI mereneläviä-painotteisia ravintoloita (sushi käy)
- Hintataso €€ — €€€, halvempi parempi
- Päänähtävyydet pitää nähdä (Casino de Monte-Carlo, Port Hercule, Promenade des Anglais jne.)
- EI museoita, suihkulähteitä, lasten museoita ellei satu reitille
- Polygone Riviera Cagnesissa on EHDOTON keskiviikkoiltapäiväksi — Primark/halpaketjushoppailu on yksi koko reissun pääsyistä, ei yritä kiertää sitä
- Tiet: kauneimmat reitit aina kun mahdollista, mutta paluut Nizzaan voivat olla nopeita (A8)

### Voice & Style

- **Kieli:** suomi pohjana
- Ranska/italia vain paikkojen ja ruokien niminä (La Merenda, barbagiuan, Place des Lices, Corniche d'Or). Älä käytä koristeena ("Une belle journée", "L'arrivée" -tyylisiä otsikoita).
- **Rekisteri:** Vogue, Condé Nast Traveller, T Magazine, Harper's Bazaar — glossy, kulturoitu, hienostunut, mutta ei tukehduttavan ranskalainen
- Henkilökohtainen koska on tehty Ninalle, Nitalle, Eskolle — ei anonyymeille lukijoille
- Mainitse nimet luonnostaan, ei tunge esiin
- Esko = le pilote, Nina = la navigatrice, Nita = la DJ (lukittu)
- Älä käytä emojeja, ei "wow" tai "amazing", ei klisheitä

### Tärkeä yksityiskohta toukokuun ajankohdasta

Cannesin elokuvajuhlat alkavat 12.5.2026. Te olette siellä juuri ennen — kaupunki on virittäytymässä mutta ei vielä tukossa. Tämä on hyvä tarina lehteen.

---

## SISÄLTÖ — RAVINTOLAT, PAIKAT, REITIT (kaikki tarkistettu)

### NIZZA — keskiviikko & lauantai

**La Merenda (lounas, ke)**
- Osoite: 4 Rue Raoul Bosio, 06300 Nice
- Ei puhelinta, ei luottokorttia. Varaus paikan päällä päivää aikaisemmin tai Facebook/Instagram
- Chef: Dominique Le Stanc, ex-Hôtel Negresco / Le Chantecler (kaksi Michelin-tähteä), jätti tähdet
- "Niissä on liikaa logistiikkaa kulinaarisen taiteen suhteen" — Le Stancin oma sitaatti
- Kymmenen pöytää, paperi pöytäliinoina, kaikki tulee Cours Saleyalta polkupyörällä
- Niçoise-keittiö: pissaladière, panisses, courgette-kukkabeignet, Provençal-pata, stockfish
- Hinta: €€

**Le Bistrot d'Antoine (illallinen, ke vaihtoehto)**
- 27 Rue de la Préfecture, 06300 Nice
- +33 4 93 85 29 57
- Chef: Armand Crespo
- Niçoise-bistro, paikalliset, ei ironiaa
- €€

**Cours Saleya (markkinatori, kävelyreitti)**
- Vieux Nice'in sydämessä
- Marché aux Fleurs ti-su 6-17.30
- Ma antiikkitori
- Toukokuussa: tomaatteja, mansikoita

**Promenade des Anglais (kävely)**
- Klassinen rantapromenadi
- Kuuluisat siniset tuolit (chaises bleues)
- Sininen on tismalleen "niçoiselainen sininen"

**Colline du Château (näköala)**
- Vieux Nice'n yläpuolella
- Hissi (ilmainen) tai portaat
- Avoinna 8.30-20.00
- Näkymä koko Baie des Anges'lle ja Vieux Nice'lle

**Café Marché (aamiainen, lauantai)**
- Cours Saleyan reunassa
- Aamukahvi, croissant, paikalliset lukevat Nice-Matinia

### CAGNES-SUR-MER — keskiviikko iltapäivä

**Polygone Riviera**
- 117 Avenue des Alpes, 06800 Cagnes-sur-Mer
- Juna Gare de Niceltä ~14 min, ~3 €, 4 lähtöä/h
- 10 min kävely asemalta
- Iso ulkoilmakauppakeskus (avattu 2015): Primark, Zara, H&M, Sephora, Mango, Bershka jne.
- Avoinna ma-la 10-20
- Käsittele rehellisesti, älä yritä naamiointaa "designer"-paikaksi. Tämä on iltapäivä jonka annetaan itselleen ilman pahoittelua.

### MONACO — torstai lounas

**Marché de la Condamine + La Halle Gourmande**
- Place d'Armes, 98000 Monaco
- Vihitty 1880
- Auki päivittäin 7-15
- Kaksikymmentä myyjää, 5 lounaspaikkaa joiden tiskillä monacolaiset itse syövät
- Maison des Pâtes -tiski: prinssillisen perheen virallinen pastatoimittaja vuodesta 1977
- Erikoisuudet: barbagiuan (Monacon kansallisruoka, paistettu pasteija lehtimangoldilla, ricotta, parmesaani), socca, pissaladière, fougasse
- Hinta: €7-25 / annos. Lounas yhteensä ~15 €/hlö.

**Casino de Monte-Carlo (sightseeing, ulkoa)**
- Place du Casino
- Suunnittelija: Charles Garnier — sama mies joka teki Pariisin oopperan
- Belle Époque -fasadi
- Aukio kannattaa kävellä
- Sisäänpääsy salonkeihin alk. 18 €
- Pukukoodi: ei shortseja, miehille kaulus

**Port Hercule (sightseeing, kävely)**
- Monacon päämuilu
- Jakhdtien näkemiseen ja kävelyreitiksi
- Liikkuu aina jonkun toisen ihmisen elämä jota on hauska seurata

### GRANDE CORNICHE — torstai aamu (Nizza → Monaco)

- Tie D2564, lähtee Nizzan keskustasta itään
- Korkein kolmesta cornichesta (~500 m merenpinnan yläpuolella paikoitellen)
- Rakentanut Napoleon I, seuraa roomalaisten Via Julia Augustaa
- ~25 km, ~45 min ilman pysähdyksiä
- Hitchcockin tie To Catch a Thief (1955) — Grace Kelly ja Cary Grant, kuuluisin takaa-ajokohtaus
- Grace Kelly tuli Monacon ruhtinattareksi 1956, kuoli 1982 onnettomuudessa joka tapahtui paikallisten mukaan tämän tien näköalapaikalla

**Pysähdys: La Turbie**
- Pieni kylä Grande Corniche'n varrella
- Trophée d'Auguste — roomalainen muistomerkki vuodelta 6 eaa.
- Näkymä, jolla Monaco näyttää alhaalla mallirakennelmalta

### SANREMO — torstai iltapäivä/ilta (Italia)

- ~50 min Monacosta, A10/A8 kautta
- Italian raja Mentonissa lähes huomaamaton

**La Pigna (vanhakaupunki)**
- Labyrinttina mäen rinteessä
- Kapeat kujat, kivikaaret, harmaat seinät
- Pysäköi Casino di Sanremon lähelle
- Hiljaisempi ja todellisempi kuin yksikään ranskalainen kylä
- Parhaimmillaan iltapäivän kullassa

**Urbicia Vivas Ristorante (illallinen)**
- Salita S. Bernardo, 19, 18038 Sanremo
- Pieni aukio La Pignan reunalla
- Ravioli burrata, courgette-ravioli, pesto kaikessa muodossaan (Liguria on peston kotipaikka)
- 8-10 pöytää
- Varaus paikan päällä lounaan aikana
- €€

**Vaihtoehto: Taverna Al 29**
- Hidden gem -maine, intiimi
- Samalla alueella, paikallinen italialainen

### CANNES — perjantai lounas

- ~45 min Nizzasta A8-moottoritietä

**Aux Bons Enfants (lounas)**
- 80 Rue Meynadier, 06400 Cannes (Le Suquet'n juurella)
- Perustettu 1935
- Käteinen vain (puhelin tuli vasta hiljattain)
- Perhe Giorsetti, chef Luc, neljäs sukupolvi
- Kaikki tuotteet kahdensadan metrin päässä olevalta Marché Forville'ltä joka aamu
- Kiinteä menu 41 €: alkuruoka, pääruoka, jälkiruoka
- Spesialiteetit: petits farcis niçois, naudanlihaposki Provençal-tyyliin, kotitekoinen gnocchi, talon rommibaba
- Avoinna ti-la, lounas + illallinen
- Suljettu sunnuntai, maanantai, torstai-lounas
- €€

**Le Suquet (vanhakaupunki, kävely)**
- Cannesin länsipää, mäki
- Kapeat kujat ylös kohti Notre-Dame d'Espérance -kirkkoa
- Näkymä yli sataman ja Lérins-saarten
- Vältä Croisettea — vain vilkaisu jos haluatte nähdä punaisia mattoja pystyttämässä

### CORNICHE D'OR — perjantai iltapäivä (Cannes → Saint-Tropez)

- Tie D559 / D6098, ~45 km Saint-Raphaëlistä La Napouleen
- Vihitty 1903, Touring Club de France'n aloitteesta, presidentti Abel Ballif
- Pääinsinöörit Perier ja Imbert
- Tietä ei ole laajennettu vuoden 1950 jälkeen — mutkat ovat samat
- Alkaa La Napoulesta (Cannesin länsipuolelta) ja päättyy Saint-Raphaëliin
- Punaiset rhyolite/porfyyrikalliot, vulkaaninen alkuperä
- Cannes → Saint-Tropez tätä reittiä: ~1h 45 min - 2h
- A8-moottoritie vaihtoehtona: ~1h 15 min

**Pysähdys I: Pointe de l'Esquillon**
- Théoulen jälkeen
- Näköalapaikka oikealla, pysäköinti tien reunassa
- Kuva: punaiset kalliot ja Cap Roux taustalla

**Pysähdys II: Cap du Dramont & Île d'Or**
- Agayn jälkeen
- Pieni saari merellä, vanha torni
- Sanotaan että Hergé sai siitä idean Tintin Mustan saaren torniin
- Parkkipaikka rannan vieressä

**Pysähdys III: Calanque d'Anthéor**
- Pieni piilolahti rautatiesillan alla
- Helppo missata
- Aja hitaasti Anthéorin halki, katso oikealle juuri sillan jälkeen

**Théoule-sur-Mer (kahvi tarvittaessa)**
- Pieni kaupunki, kahvilateräsi
- Bensa-asema (viimeinen ennen Esterelia)

### SAINT-TROPEZ — perjantai iltapäivä/ilta

- ~45 min ajoa Esterelin tien jälkeen

**Place des Lices**
- Vanhakaupungin sydän
- Plataanit, pétanque-pelaajat ympäri vuoden

**Citadelle**
- Lyhyt kiipeäminen näkymien takia (älä sisälle museoon)

**Sataman kävely**
- Veneet liikkuvat hellästi kuin nukkuvat
- Toukokuussa rauhallinen, kapeat kujat tilaa

**Shoppailu: Rue Gambetta + Rue Allard**
- Sézane, Hartford
- Rondini, 16 Rue Georges Clemenceau — käsintehdyt St-Tropez-sandaalit vuodesta 1927, Brigitte Bardot oli asiakas

**Le Tigrr Saint-Tropez (illallinen)**
- 14 Avenue Paul Signac, 83990 Saint-Tropez
- Hôtel Ermitage'ssa, Citadellen juurella
- +33 4 94 81 08 10
- Terassilta yksi kaupungin parhaista näkymistä satama + meri
- Aasialainen — japanilais-thai, sushi, modernimpi kuin Saint-Tropezin perinne
- Auki ympäri vuoden, päivittäin
- Pukukoodi: smart and elegant
- €€€

**Paluu Nizzaan**
- A8-moottoritie ~1h 25 min
- Katto kiinni yöksi

---

## DESIGN-PÄÄTÖKSET (lukittu)

### Typografia

- **Otsikkofontti:** Bodoni Moda (Google Fonts) — moderni Didone, vahva kontrasti
- Vaihtoehto jos ei lataudu: Playfair Display tai GFS Didot
- **Leipätekstifontti:** voi olla seriffi (esim. Bodoni Moda Text -kokoinen) tai sans (esim. Söhne, Inter Tight, Manrope)
- EI Inter, Roboto, Arial, system fonts — kielletty, geneeriset
- Otsikoissa vahva kontrasti, optical sizing 96
- Italics seriffeissä erityisen kauniita

### Väripaletti

```
--ivory:  #FAF6EE   /* lämmin off-white pohja */
--ink:    #161613   /* lähes-musta teksti */
--rouge:  #B2402A   /* Esterelin punainen — pää-aksentti, otsikoissa, pull quoteissa */
--bleu:   #1E3A5C   /* Riveran sininen — toinen aksentti, numeroinneissa */
--sable:  #ECE3CD   /* vaalea hiekka — taittolaatikoiden tausta */
--line:   #C9BFA6   /* hento erotinviiva */
```

### Taittokielet (ehdottomat)

- A4-pysty sivuille, A3-vaaka aukeamille (.spread)
- Marginaalit anteliaita, ei ahdettuja
- Yksi vahva kuva saa kantaa koko aukeamaa (täysibleed)
- Pull quotet isoja, italics, rouge-värisellä, alla pieni viiva
- Drop capit valikoiden, ei joka kappaleeseen
- Eyebrow-otsikot pienet, harvennetut, isolla, rouge — esim. "— LE CARNET DE VOYAGE —"
- Folio (sivunumero) alalaidassa hennosti
- Paljon ilmaa, ei tukehduttavaa
- Älä imitoi 90-luvun verkkoluonnosta — tämä on lehti, ei nettisivu

### Sivurakenne (suositus, voit hienosäätää)

| Sivu | Sisältö |
|---|---|
| Kansi (s. 1) | Täysi kuva (Esterel, Corniche d'Or aamuvalossa), iso RIVIERA-otsikko, alle nimet, päivämäärät |
| Avausaukeama (s. 2-3) | Vasemmalla SVG-kartta koko reitistä, oikealla introteksti + "la distribution" (Esko/Nina/Nita rooleineen) |
| Päivä I — Nizza (s. 4-5) | La Merenda, Le Stanc, Cours Saleya |
| Polygone (s. 6) | Cagnesin shoppailu rehellisesti |
| Päivä II hero — Grande Corniche (s. 7-8) | Täysi kuva + Hitchcock-tarina |
| Monaco + Sanremo (s. 9-10) | Condamine, La Pigna, Urbicia Vivas |
| Päivä III hero — Corniche d'Or (s. 11-12) | Täysi kuva Esterelin punaisista kallioista + Aux Bons Enfants |
| Kolme pysähdystä + Saint-Tropez (s. 13-14) | Mile-markerit, Le Tigrr |
| Päivä IV — Lentement (s. 15) | Nizza-aamu, lähtö |
| Address Book (s. 16) | Kaikki paikat osoitteineen |
| Soundtrack & Notes (s. 17) | Soittolista per päivä + petites notes |
| Still Going (s. 18) | Kaverikuva, hellin sivu |

---

## VALMIIT TEKSTIT — SUOMEKSI

### KANSI

> **RIVIERA**
> Nizzasta Saint-Tropeziin, Monacon ja Sanremon kautta
> NINA · NITA · ESKO
> 6 — 9 mai 2026
> Mini Cabriolet

### AVAUSAUKEAMAN INTRO

Toukokuun toisella viikolla Riviera ottaa syvän henkäyksen ennen kuin Cannes täyttyy elokuvajuhlista ja koko rannikko muuttuu valokuvaamoksi. Kaksitoista päivää ennen punaista mattoa on parasta aikaa olla täällä: Vieux Nice'in cafeissa istuvat vielä paikalliset, Saint-Tropezin sataman terasseilla on tilaa istua, ja Esterelin punaiset kalliot — Hitchcockin Grace Kellyn ne, jotka vilahtavat To Catch a Thief -elokuvan kuuluisimmassa takaa-ajossa — ovat tismalleen sen värisiä mitä toukokuun valo niiltä vaatii.

Tämä on neljä päivää, kaksi rantaviivaa ja yksi auto. Mini Cooper Cabriolet, katto auki kun se on auki. Nizza tukikohtana joka yö, koska parhaat road tripit ovat sellaisia, joista pääsee kotiin omaan sänkyyn.

Keskiviikkona laskeudutaan Nizzaan ja löydetään lounas Vieux Nice'istä. Torstaina Mini ottaa Grande Cornichen Monte Carloon, sieltä rajan yli Italiaan ja Sanremon vanhakaupunkiin. Perjantaina lähdetään aikaisin lännelle päin Cannesin ja Esterelin punaisten kallioiden kautta Saint-Tropeziin — se päivä joka annetaan tielle. Lauantaina Nizza vielä kerran, hitaasti, ja sitten kotiin.

**La distribution -laatikko:**
- ESKO · le pilote
- NINA · la navigatrice
- NITA · la DJ

### PÄIVÄ I — NIZZA (L'arrivée)

**Eyebrow:** — mercredi · jour I —
**Otsikko:** L'arrivée
**Deck:** Vieux Nice'in kapeat kujat, niçoise-bistro jolla ei ole puhelinta, ja iltapäivä jolla on yksi selvä tehtävä.

Lentokenttä on Nizzan keskustasta vain neljätoista minuuttia. Siinä ajassa ei ehdi miettiä mitään, ja se on hyvä — Vieux Nice'iin pitää astua suoraan miettimättä. Kapeat kujat, ochre-värit ulkoseinillä, naisten ääniä parvekkeilta, ja Cours Saleyan markkinatori, jossa kaikki näyttävät tuntevan toisensa. Torilla on toukokuussa erityisesti tomaatteja ja mansikoita, ja vanha mies kirsikka-asetelmansa takaa nyökkää sinulle tai ei nyökkää, riippuen päivästä.

Lounas on jo varattu — tai oikeastaan se on pyydetty, koska La Merendaa ei voi varata puhelimitse. Sillä ei ole puhelinta. On Facebook ja Instagram, ja paikan päällä koputtaminen edellisenä päivänä. Niçoise-bistro joka on siellä missä se on aina ollut: neljä Rue Raoul Bosio, kymmenen pöytää, paperi pöytäliinoina, ja Dominique Le Stancin keittiö. Jos nimi ei sano mitään, se sanotaan näin: Le Stanc oli Hôtel Negrescon Le Chantecler -ravintolan keittiössä, ja hänellä oli siellä kaksi Michelin-tähteä. Hän jätti ne. "Niissä on liikaa logistiikkaa kulinaarisen taiteen suhteen," hän sanoi. Nyt hän polkee polkupyörällään joka aamu Cours Saleyalle ja palaa sen kanssa, mitä päivä antoi.

Listalla on pissaladière — pieni leipäpohjainen sipuli-anjovis-piiras, joka on Nizzan keittiön sydän — paniserit, courgette-kukkabeignet, Provençal-pata. Käteinen vain.

**Pull quote:**
> Le Stanc jätti kaksi Michelin-tähteä, koska niissä oli liikaa logistiikkaa.

### POLYGONE (Cagnesin iltapäivä)

**Eyebrow:** — mercredi · l'après-midi —
**Otsikko:** Polygone

Cagnes-sur-Mer on neljätoista minuuttia junalla Gare de Nice-Villeltä. Junat lähtevät neljä kertaa tunnissa, lippu maksaa alle kolme euroa, ja vaunut ovat kuin pieni saareke jossa ranskalaiset koululaiset menevät kotiin.

Polygone Riviera on kymmenen minuutin kävelyn päässä asemalta. Se ei yritä olla mitään muuta kuin se on: iso ulkoilmakauppakeskus, jossa on Primark, Zara, H&M, Sephora, Mango, Bershka — kaikki ne ketjut, joita Vieux Nice'in kapeissa liikkeissä ei ole, ja jotka oikeasti tarvitset kun haluat ostaa kymmenen vaatekappaletta yhden hinnalla. Käytävät ovat aurinkoisia, palmuilla on kasvurytmi, ja puolessavälissä on suihkulähde. Tämä on iltapäivä jonka annatte itsellenne ilman pahoittelua.

Iltakuuteen mennessä ollaan taas Vieux Nice'in puolella, kassit pulleina, ja illan ensimmäinen lasi viiniä on Le Bistrot d'Antoinen terassilla, jossa Armand Crespo tarjoilee niçoise-luokkaa ilman ironiaa.

### PÄIVÄ II — GRANDE CORNICHE (La haute route)

**Eyebrow:** — jeudi · jour II —
**Otsikko:** La haute route
**Deck:** Hitchcockin tie Monacoon, Marché de la Condaminen barbagiuan, ja iltapäivän valossa oleva Sanremo.

Aamu alkaa toisesta kahvista. Ensimmäinen otetaan rauhassa hotellissa, toinen kävelyllä auton luokse, ja silloin on jo tarpeeksi valoa nähdä Mini Cabriolet'n katon kannen liikkuvan auki. Grande Corniche lähtee Nizzasta D2564-tienä ja kiipeää välittömästi. Se on korkein kolmesta cornichesta, sen rakensi Napoleon I, ja se seurasi roomalaisten Via Julia Augustaa. Paikoitellen ollaan viittäsataa metriä merenpinnan yläpuolella.

Tätä tietä Hitchcock kuvasi To Catch a Thief -elokuvansa: Grace Kelly, joka pelottelee Cary Grantia kun hän painaa kaasua hiusneulamutkaan. Kolme vuotta myöhemmin Kelly tuli Monacon ruhtinattareksi. Kahdeksantoista vuotta myöhemmin hän kuoli onnettomuudessa, joka tapahtui — paikallisten mukaan — eräällä tämän tien näköalapaikalla.

Pysähtykää La Turbie'ssa. Pieni kylä, jossa on roomalaisten Trophée d'Auguste, jättikokoinen torni vuodelta 6 eaa., ja sen takaa näkymä, jolla Monaco näyttää alhaalla mallirakennelmalta. Tämä on ensimmäinen pull over here -hetki päivässä.

### MONACO (Condamine)

**Eyebrow:** — jeudi · le déjeuner —
**Otsikko:** Condamine

Monaco näyttää sellaiselta kuin Monaco näyttää: Casino de Monte-Carlon Belle Époque -fasadi (jonka suunnitteli Charles Garnier — sama mies joka teki Pariisin oopperan), Port Hercule jonka jakhdtit eivät osaa rauhoittua, ja kalliotie joka kiertää Le Rocher -niemen päälle Prinssin palatsille. Nähkää nämä. Casino-aukio kannattaa kävellä, sisälle voi pistäytyä jos pukukoodi sallii (ei shortseja, miehille kaulus), ja Port Herculen reunaa kannattaa kävellä ainakin kerran.

Lounas on muualla. Marché de la Condamine, Place d'Armes. Vihitty 1880, halli sekä ulkomarkkinat ja sisähalli nimeltä La Halle Gourmande. Tilatkaa barbagiuan — Monacon kansallisruoka, paistettu pasteija lehtimangoldilla, ricotta-täytteellä ja parmesaanilla. Annos pestoraviolea Maison des Pâtes -tiskillä, joka on toiminut prinssillisen perheen virallisena pastatoimittajana vuodesta 1977. Yhteensä viisitoista euroa, ja Monacossa hinta on osa tarinaa.

### SANREMO (La Pigna)

**Eyebrow:** — jeudi · l'après-midi —
**Otsikko:** La Pigna

Italian raja Mentonissa on niin huomaamaton että helposti ajaa sen ohi. Sanremoon on Monacosta neljäkymmentäviisi minuuttia. Italia muuttuu autossa kahdessa minuutissa: kyltit, talojen värit, mainokset gelaterioista. Sanremo on suurempi ja tomumpi kuin sen ranskalaiset naapurit, ja juuri se on sen viehätys — se on kaupunki, ei kuvauspaikka.

Pysäköikää lähelle Casino di Sanremoa ja kävelkää La Pignaan: vanhaan kaupunkiin, joka kohoaa labyrinttina mäen rinteessä. Kapeat kujat, kivikaaret, harmaat seinät, joista joku on maalannut kulman vihreäksi. Hiljaisempi ja todellisempi kuin yksikään ranskalainen kylä jonka olette tänä viikonloppuna nähneet.

Illallinen Urbicia Vivasissa, pienellä aukiolla La Pignan reunalla. Ravioli burrata, courgette-ravioli, pesto kaikessa muodossaan koska Liguria on pestonsa kotipaikka. Varatkaa paikan päällä lounaan aikana. Paluu Nizzaan A8-moottoritietä illan hämärässä — viisikymmentä minuuttia, katto yöksi kiinni.

### PÄIVÄ III — LA CORNICHE D'OR (hero)

**Eyebrow:** — vendredi · jour III —
**Otsikko:** La Corniche d'Or
**Deck:** Cannes ennen festivaaleja, neljäkymmentäviisi kilometriä punaista kalliota merta vasten, ja Saint-Tropez ennen kuin se herää.

Lähtö ennen yhdeksää, koska tämä on päivä jolla tielle annetaan oma osansa. Nizzasta Cannesiin A8-moottoritietä, kolme neljäsosaa tuntia, ei yritystä tehdä siitä mitään — moottoritie on moottoritie ja Cannes on neljäkymmentäviisi minuuttia länteen. Se mihin matkaa kannattaa käyttää, on Cannesin jälkeen.

Cannes näyttää tällä viikolla siltä, mitä se on toukokuun toisella viikolla joka vuosi: punaiset matot pystytetään ylähuomenista, työntekijöitä radiopuhelimet kädessä, kameramiehiä jotka eivät vielä tiedä mihin asettua. Festivaalit alkavat tasan kahdentoista päivän päästä. Tämä on hiljaisin viikko, jonka Cannes saa, ja se on samalla sen jännittävin: kaupunki on virittäytymässä jonkin sellaisen ympärille mitä se ei vielä ole.

Suunnatkaa Le Suquet'hen, vanhakaupungin mäelle Cannesin länsipäässä. Kapeat kujat kiipeävät ylös kohti Notre-Dame d'Espérance -kirkkoa, ja niiltä avautuu näkymä yli sataman ja Lérins-saarten. Lounas on Aux Bons Enfants'issa, 80 Rue Meynadier — Le Suquet'n juurella, perustettu 1935, käteinen vain. Neljäs sukupolvi Giorsetti — chef Luc — pyörittää keittiötä, ja kaikki tulee kahdensadan metrin päässä olevalta Marché Forville'ltä joka aamu. Kiinteä neljäkymmentäyhden euron menu: alkuruoka, pääruoka, jälkiruoka. Petits farcis niçois, naudanlihaposki Provençal-tyyliin, kotitekoinen gnocchi, talon rommibaba.

**Callout: CASH ONLY**
> Aux Bons Enfants ei ota kortteja. Nostakaa Cannesissa käteistä ennen lounasta — vähintään 50 €/henkilö juomineen. Ravintolan vieressä on pankkiautomaatti.

### KOLME PYSÄHDYSTÄ

**Eyebrow:** — les trois arrêts · cannes → saint-tropez —
**Otsikko:** Kolme pysähdystä

**I. Pointe de l'Esquillon**
Théoulen jälkeen, näköalapaikka oikealla. Pysäköintipaikka tien reunassa. Astukaa autosta. Kuva: punaiset kalliot ja Cap Roux taustalla.

**II. Cap du Dramont & Île d'Or**
Agayn jälkeen. Pieni saari merellä, vanha torni — sanotaan että Hergé sai siitä idean Tintin Mustan saaren torniin. Parkkipaikka rannan vieressä.

**III. Calanque d'Anthéor**
Pieni piilolahti rautatiesillan alla. Helppo missata. Ajakaa hitaasti Anthéorin halki ja katsokaa oikealle juuri sillan jälkeen.

**Pull quote (iso, alla viiva):**
> Corniche d'Or vihittiin vuonna 1903. Sen mutkat ovat yhä samat kuin silloin — tietä ei ole laajennettu vuoden 1950 jälkeen.

### SAINT-TROPEZ (Avant l'été)

**Eyebrow:** — vendredi · saint-tropez —
**Otsikko:** Avant l'été

Saint-Tropez toukokuussa on Saint-Tropez ennen kuin Saint-Tropezista tulee Saint-Tropez. Beach clubit ovat juuri ja juuri auki. Kapeilla kaduilla on tilaa. Place des Lices'in plataanien alla pelataan pétanquea kuten ympäri vuoden.

Kävelkää sataman reunaa, kapeat kujat ylös kohti Citadellea, ja Place des Licesin yli kohti Rue Gambettaa ja Rue Allardia — siellä ovat ostospaikat. Yksi nimi: Rondini, joka on tehnyt St-Tropez-sandaaleja vuodesta 1927. Brigitte Bardot oli asiakas.

Illallinen Le Tigrr'illä, joka sijaitsee Hôtel Ermitage'ssa Citadellen juurella ja jonka terassilta avautuu yksi kaupungin parhaista näkymistä. Aasialainen — sushia, japanilais-thai-vaikutteita, ja se on tehty vakavasti. Pukukoodi: smart and elegant.

Yhdeltätoista lähdetään takaisin. A8 takaisin Nizzaan myöhään, katto yöksi kiinni. Tunti kaksikymmentäviisi.

### PÄIVÄ IV — LENTEMENT

**Eyebrow:** — samedi · jour IV —
**Otsikko:** Lentement

Lauantai on hidas tarkoituksellisesti. Aamukahvi otetaan jossain Vieux Nice'in pikkukahvilassa joka avaa kahdeksalta — esimerkiksi Café Marché, suoraan Cours Saleyan reunassa, jonka pöydissä paikalliset lukevat Nice-Matinia ja kommentoivat sitä ääneen toisilleen. Tilatkaa lasi tuoremehua ja croissant.

Sitten kävely. Vaihtoehtoja on kaksi. Promenade des Anglais, klassinen reitti palmujen ja niiden sinisten tuolien välissä — niillä on oma fanikuntansa, ja niiden sininen on tismalleen sama sininen kuin niçoiselainen sininen jonka tunnistaa kaikkialta. Tai mäen päälle, Colline du Château, hissillä tai jaloin viidessätoista minuutissa, ja sieltä avautuu koko Baie des Anges, koko Vieux Nice ja koko Promenade yhdellä silmäyksellä. Tämä on viimeinen kuva jonka otatte ennen kuin menette lentokentälle.

Lentokenttä on neljätoista minuuttia.

---

## ADDRESS BOOK

### Mercredi · Nizza & Cagnes

**La Merenda** 4 Rue Raoul Bosio, 06300 Nice · Pas de téléphone · Cash only · Varaa paikan päällä päivää aikaisemmin · €€

**Le Bistrot d'Antoine** 27 Rue de la Préfecture, 06300 Nice · +33 4 93 85 29 57 · €€

**Polygone Riviera** 117 Av. des Alpes, 06800 Cagnes-sur-Mer · Juna Gare de Niceltä ~14 min · Avoinna ma–la 10–20

### Jeudi · Monaco & Sanremo

**Marché de la Condamine** Place d'Armes, 98000 Monaco · Auki päivittäin 7–15 · Maison des Pâtes — prinssillisen perheen pasta vuodesta 1977 · €

**Casino de Monte-Carlo** Place du Casino, 98000 Monaco · Pukukoodi: ei shortseja, miehille kaulus · Aukio + ulkokuva ilmainen · Salongit alk. 18 €

**Urbicia Vivas Ristorante** Salita S. Bernardo, 19, 18038 Sanremo · Pieni — varaa paikan päällä lounaalla · €€

### Vendredi · Cannes & Saint-Tropez

**Aux Bons Enfants** 80 Rue Meynadier, 06400 Cannes · Cash only · perustettu 1935 · Avoinna ti–la (sulj. su, ma, to-lounas) · Kiinteä menu 41 € · €€

**Le Tigrr Saint-Tropez** 14 Avenue Paul Signac, 83990 Saint-Tropez · Hôtel Ermitage · +33 4 94 81 08 10 · Smart and elegant · €€€

**Rondini** 16 Rue Georges Clemenceau, 83990 Saint-Tropez · Käsintehdyt St-Tropez-sandaalit vuodesta 1927

### Samedi · Nizza

**Cours Saleya** Markkinatori, Vieux Nice · Marché aux Fleurs ti–su 6–17.30 · Maanantaisin antiikkitori

**Colline du Château** Vieux Nice · Hissi (ilmainen) tai portaat ylös · Avoinna 8.30–20.00

---

## SOUNDTRACK

**— mercredi · l'arrivée —**
- Françoise Hardy · Tous les garçons et les filles
- Charlotte Gainsbourg · Heaven Can Wait
- Serge Gainsbourg · La Décadanse

**— jeudi · grande corniche —**
- Paolo Conte · Via con me
- Mina · Tintarella di luna
- Ennio Morricone · Chi Mai

**— vendredi · corniche d'or —**
- Air · La femme d'argent
- Phoenix · Lisztomania
- Stereolab · French Disko

**— samedi · le départ —**
- Yann Tiersen · La Valse d'Amélie
- Françoise Hardy · Le temps de l'amour

---

## LES PETITES NOTES

- Käteinen mukaan. Kahdesta paikasta (La Merenda, Aux Bons Enfants) ei voi maksaa kortilla.
- Pukukoodi Le Tigrrillä on smart and elegant. Ei rantavaatteita.
- Tankatkaa Mini Cannesissa ennen Esterelia. Tien varrella ei ole bensa-asemaa kuin Théoulessa.
- Cannesin festivaalit alkavat tasan kahdentoista päivän päästä. Älkää yllättykö jos näette Croisettella punaisen maton pystyttämistä.
- Italian raja: passi mukaan, ei tarvita, mutta pidä silti.
- Mini Cabriolet'n katon avaaminen ja sulkeminen onnistuu liikkeelläkin alle 30 km/h.
- Varatkaa Le Tigrr hyvissä ajoin: pieni paikka, etenkin terassilta on rajatusti pöytiä.

---

## STILL GOING (viimeinen sivu)

- **Kuva:** friends.jpg (toimitetaan erikseen — 1080×590 px, kolmen ystävän vanha kuva, tunteellinen)
- **Käsittely:** Lämmin seepia tai mustavalkoinen. CSS-filter: `sepia(0.45) contrast(1.05) brightness(0.97) saturate(0.85)` toimii hyvin.
- **Kehys:** Valkoinen valokuvakehys, hieman vinossa (rotate -1.2deg), pehmeä varjo. Kuva keskellä sivua, paljon valkoista tilaa ympärillä.
- **Eyebrow:** — et toujours —
- **Otsikko:** Still going.
- **Alla:** Nina, Nita & Esko · Côte d'Azur · Mai 2026
- **Aivan alalaidassa:** — FIN —

---

## TEKNISET VAATIMUKSET

### Mitä käyttää

- HTML + CSS rakentamiseen, ei JavaScript-frameworkkia (paitsi tarvittaessa SVG-kartan rakentamiseen)
- Google Fonts typografiaan (Bodoni Moda + sopiva pari)
- Playwright PDF-generointiin — `chromium.launch().new_page().goto('file:///...').pdf()` tukee modernin CSS:n täysin
- Vaihtoehto: weasyprint (`pip install`)
- ÄLÄ käytä wkhtmltopdf, se on liian vanha
- Kuvat: lataa oikeat valokuvat paikalliseen `images/` -kansioon, viittaa relatiivisesti
- Lähteet: Wikimedia Commons (suora upload-URL), Unsplash (virallinen API jos avain saatavilla, tai napsi tunnettuja CDN-URL:eja Unsplashin sivuilta), Pexels API
- ÄLÄ käytä source.unsplash.com — palvelu on lopetettu

### Iterointiprosessi

1. Rakenna ensimmäinen versio
2. Generoi PDF
3. Avaa ja katso
4. Korjaa: typografia, välistys, kuvien koot, sivujen tasapaino
5. Toista kunnes näyttää oikeasti hyvältä lehdeltä, ei HTML-luonnokselta
6. Vasta sitten esitä käyttäjälle

### Mitä etsiä taittovirheistä

- Tekstiä ei pidä jäädä "leijumaan" tyhjään tilaan
- Kuvien pitää olla rajatut hyvin (object-fit: cover)
- Otsikoiden ja leipätekstin välissä riittävä hierarkia
- Pull quotet erottuvat selvästi, eivät katoa
- Folio (sivunumero) ei häiritse mutta on löydettävissä
- Sidotut sivut (.spread) menevät A3-vaakaan, eivät kahteen A4:ään

### Referenssejä taittoon

- **Cereal Magazine** — minimalistinen, rauhallinen, paljon ilmaa
- **Kinfolk** — lämpimät sävyt, hidas rytmi, pohjoismainen herkkyys
- **T: The New York Times Style Magazine** — modernit Didonen otsikot, rohkeat hero-aukeamat
- **Condé Nast Traveller** — upeat valokuvat, address book -palstat
- **Vogue** — rikas typografinen hierarkia, pull quotet

---

## TIEDOSTOT JOITA TARVITSET

- **friends.jpg** — kaverikuva, käyttäjä toimittaa erikseen (1080 × 590 px, JPEG). Käsittele seepiaksi tai B&W. Sijoita Still Going -sivulle.
- **Kaikki muu kuvamateriaali** — sinun pitää hakea ja ladata itse:
  - Esterel/Corniche d'Or (kansi + päivä III hero)
  - Vieux Nice / Cours Saleya
  - Grande Corniche (päivä II hero)
  - Casino de Monte-Carlo + Port Hercule
  - Sanremo La Pigna / vanhakaupunki
  - Cannes Le Suquet
  - Saint-Tropez satama tai Place des Lices
  - Promenade des Anglais (siniset tuolit)

---

## VIIMEINEN MUISTUTUS

Tämä on ystävien välinen lehti, ei kaupallinen julkaisu. Sen pitää tuntua henkilökohtaiselta — Nina, Nita ja Esko nähdessään tämän pitää tuntea että se on tehty heille. Mutta sen pitää myös olla oikeasti kaunis lehti, ei innokas luonnos. Magazine-tason taitto, oikeat valokuvat, hiottu typografia. Älä toimita ennen kuin olet ylpeä siitä mitä rakensit.
