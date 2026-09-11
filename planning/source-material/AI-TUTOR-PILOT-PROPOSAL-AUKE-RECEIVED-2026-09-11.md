# Pilotvoorstel: SLO-gekoppelde, Solid-gebaseerde AI-tutor voor het Nederlandse primair onderwijs

## 1. Doel

Deze pilot onderzoekt of een AI-tutor bestaande leermiddelen in het Nederlandse primair onderwijs kan versterken, zonder te concurreren met uitgevers, educatieve platforms of leraren.

De tutor is **geen vervanging van de leraar**, de lesmethode of het platform van de uitgever. Het is een **door de leraar aangestuurde ondersteuningstool** die individuele leerlingen helpt om een duidelijk afgebakend leerdoel beter te oefenen en te begrijpen.

De pilot heeft twee hoofddoelen:

1. **Aantonen wat de waarde is van integratie met de SLO-curriculumdata** als gemeenschappelijke, controleerbare curriculumlaag voor leerdoelen, leermiddelen, AI-ondersteuning, voortgang en rapportage.
2. **Aantonen hoe Solid in het onderwijs gebruikt kan worden** voor privacyvriendelijke opslag van leergegevens, waarbij leerling, leraar en school inzicht en controle houden over data en toegang.

## 2. Voorgestelde scope

De aanbevolen eerste scope is:

> **Rekenen-wiskunde, groep 4-5, gericht op getallen en bewerkingen.**

Mogelijke deelonderwerpen:

- optellen en aftrekken tot 100 en 1000;
- automatiseren;
- tafels;
- beginnend vermenigvuldigen en delen;
- uitleg van rekenstrategieën;
- feedback op veelvoorkomende misvattingen.

Deze scope is bewust smal gekozen. Rekenen-wiskunde is goed geschikt voor een eerste pilot omdat antwoorden vaak objectief controleerbaar zijn, denkstappen goed te analyseren zijn en bestaande methodes al werken met leerdoelen, oefening, observatie, remediëring en verrijking.

De pilot gebruikt bij voorkeur **echt leermateriaal van een commerciële of educatieve partner**. Als dat binnen de pilotperiode niet haalbaar is, kan open of demonstratiemateriaal als fallback worden gebruikt. De gewenste insteek blijft echter:

> Bestaand leermateriaal blijft de inhoudelijke basis. De AI-tutor voegt individuele uitleg, oefening, diagnose, feedback en Solid-gebaseerde controle over leerdata toe.

## 3. Positionering richting uitgevers en platforms

Muze wil met deze pilot geen nieuwe lesmethode, oefenbank of leermiddelenplatform bouwen.

De voorgestelde positionering is:

> Muze onderzoekt hoe bestaande leermiddelen versterkt kunnen worden met SLO-gekoppelde AI-ondersteuning en Solid-gebaseerde controle over leerlingdata.

Daarom moet de pilot vermijden om zelf een grote concurrerende contentverzameling op te bouwen. De pilot moet juist laten zien:

- hoe bestaand materiaal gekoppeld kan worden aan SLO-leerdoelen;
- hoe een leraar vanuit een methode of platform een leerdoel kan kiezen;
- hoe een AI-tutor binnen dat gekozen kader individuele ondersteuning kan bieden;
- hoe leergegevens privacyvriendelijk kunnen worden opgeslagen en gedeeld via Solid;
- hoe uitgevers en platforms hiervan kunnen profiteren zonder hun centrale rol in het leermateriaal te verliezen.

## 4. Centrale hypothese

De pilot test de volgende hypothese:

> Een door de leraar aangestuurde AI-tutor kan individuele leerlingen zinvol ondersteunen bij een smal afgebakend rekendoel, wanneer de tutor gebaseerd is op echt leermateriaal, gekoppeld is aan SLO-curriculumdata en gebruikmaakt van Solid voor controle over leerdata.

Deze hypothese valt uiteen in vier deelvragen:

1. **Curriculumhypothese**  
   Kan SLO-data dienen als gemeenschappelijke structuur om leerdoelen, materiaal, oefeningen, tutorinteracties en voortgangsrapportages aan elkaar te koppelen?

2. **Pedagogische hypothese**  
   Kan de tutor binnen een beperkt rekendomein nuttige hints, uitleg, diagnostische vragen en remediëring bieden zonder de rol van de leraar over te nemen?

3. **Solid-hypothese**  
   Kan Solid een werkbare architectuur bieden waarin klassikale doelen, leerlingvoortgang, ruwe tutorsessies en rapportages duidelijk gescheiden zijn met passende rechten?

4. **Partnerhypothese**  
   Kunnen uitgevers of digitale platforms deze tutor zien als versterking van hun bestaande aanbod, niet als concurrent?

## 5. Rollen

### Leraar

De leraar:

- kiest het actuele leerdoel;
- kiest of keurt het gebruikte materiaal goed;
- bepaalt welke leerlingen oefenen;
- stelt het gewenste eindniveau of tussendoel vast;
- bekijkt voortgangssamenvattingen;
- grijpt in wanneer de tutor aangeeft dat hulp nodig is;
- blijft verantwoordelijk voor onderwijsrichting, pedagogiek en interpretatie.

### Leerling

De leerling:

- krijgt individuele uitleg en oefening;
- kan hints vragen;
- kan fouten maken zonder dat alles automatisch met de leraar wordt gedeeld;
- ziet welke samenvatting met de leraar wordt gedeeld;
- houdt gedetailleerde leergegevens in een eigen of schoolbeheerde Solid-pod.

### AI-tutor

De tutor:

- werkt uitsluitend binnen het door de leraar gekozen leerdoel;
- leest het actuele klassendoel en de toegestane materiaalverwijzingen;
- leest relevante leerlingvoortgang;
- biedt hints, uitleg, voorbeelden en oefening;
- schrijft gedetailleerde sessiegegevens naar de leerlingpod;
- maakt een beperkte, voor de leerling zichtbare samenvatting voor de leraar.

### AI-assistent of dashboard van de leraar

De leraarassistent:

- leest alleen de rapportages die expliciet voor de leraar bestemd zijn;
- vat voortgang op klasniveau samen;
- signaleert leerlingen die extra aandacht nodig hebben;
- signaleert leerlingen die meer uitdaging aankunnen;
- heeft standaard geen toegang tot volledige tutortranscripten.

### Uitgever of platformpartner

De partner:

- levert echt leermateriaal, methodeopbouw of oefenmateriaal;
- levert eventueel metadata, lesdoelen of materiaalverwijzingen;
- beoordeelt of de tutor het bestaande aanbod versterkt;
- helpt bepalen of SLO-koppeling commercieel en onderwijskundig waardevol is.

## 6. Voorgestelde Solid-architectuur

De architectuur maakt onderscheid tussen drie soorten opslagruimtes.

### 6.1 School- of klasworkspace

Klassikale planning hoort bij voorkeur in een **school- of klasworkspace**, niet alleen in de persoonlijke pod van de leraar. Dat zorgt voor continuïteit bij ziekte, vervanging, duo-leerkrachten of vertrek van een leraar.

Deze workspace bevat:

- klassenlijst;
- huidig vak en weekplanning;
- door de leraar gekozen leerdoelen;
- koppelingen naar SLO-doelen;
- verwijzingen naar leermateriaal van de partner;
- tutorinstellingen;
- inbox voor rapportages.

### 6.2 Leraarpod

De persoonlijke pod van de leraar bevat bijvoorbeeld:

- voorkeuren;
- herbruikbare lesvoorbereidingen;
- persoonlijke assistentinstellingen;
- conceptplannen;
- professionele notities.

De leraarpod is dus niet het officiële klassenarchief, maar een persoonlijke professionele werkruimte.

### 6.3 Leerlingpod

De leerlingpod bevat:

- leerprofiel;
- voortgang per SLO-gekoppeld doel;
- tutorsessies;
- privé-oefenpogingen en hints;
- rapportages die zichtbaar zijn voor de leraar;
- auditlog van wat gedeeld is.

Het centrale privacyprincipe is:

> De leraar ontvangt pedagogische signalen, geen surveillancedata.

De ruwe tutorsessie is standaard privé. De leraar ontvangt een gestructureerde samenvatting, bijvoorbeeld:

- geoefende vaardigheid;
- huidige status;
- aantallen pogingen en hulpvragen;
- vermoedelijke misvatting;
- voorgestelde vervolgstap;
- indicatie of meer uitdaging passend is.

De leerling kan zien wat er met de leraar gedeeld wordt.

## 7. Voorbeeld van de gegevensstroom

### Voor de les

De leraar stelt in:

```text
Klas: groep 5
Vak: rekenen-wiskunde
Methode/materiaal: partnerles of oefenset
SLO-doel: gekoppelde curriculum-ID
Concrete vaardigheid: aftrekken tot 1000 met tiental-/honderdtaloverschrijding
Verwachte uitkomst: leerling kan sommen oplossen en strategie uitleggen
Tutormodus: eerst hints, geen direct antwoord vóór twee pogingen
Rapportage: weeksamenvatting plus urgente signalen
```

Dit wordt opgeslagen in de klasworkspace.

### Tijdens het oefenen

De leerling opent de tutor.

De tutor leest:

- het actuele klassendoel;
- de toegestane materiaalverwijzingen;
- de regels die de leraar heeft ingesteld;
- relevante voortgang uit de leerlingpod.

De tutor helpt daarna met uitleg, begeleide oefening, hints en korte diagnostische vragen.

### Na het oefenen

De tutor schrijft een gedetailleerde sessieregistratie naar de leerlingpod.

Daarnaast maakt de tutor een samenvatting voor de leraar, bijvoorbeeld:

```text
Ayla heeft geoefend met aftrekken over het honderdtal.
Sommen zonder hergroeperen lukken betrouwbaar.
Bij sommen met hergroeperen maakt ze nog regelmatig fouten.
Voorgestelde vervolgstap: korte instructie met plaatswaardemateriaal of getallenlijn.
```

Het volledige gesprek met de tutor wordt niet gedeeld.
De leerling kan deze rapportage zelf ook bekijken.

## 8. Deliverables aan het einde van de pilot

### 8.1 Werkend prototype

Een functioneel prototype met:

- scherm voor leraarinstellingen;
- leerlinginterface voor de tutor;
- Solid-login en toegangsflow;
- klasworkspace;
- opslag in leerlingpod;
- rapportage-inbox of dashboard voor de leraar;
- scherm waarop de leerling ziet wat gedeeld wordt.

### 8.2 SLO-curriculumintegratie

Een uitgewerkte mapping voor het gekozen rekendomein:

- relevante SLO-identifiers;
- vereenvoudigd vaardigheidsmodel;
- koppeling tussen methodedoelen en SLO-doelen;
- notities over onduidelijke of ontbrekende mappings;
- herbruikbaar mappingformaat.

### 8.3 Integratie met leermateriaal

Een kleine maar echte materiaalintegratie:

- materiaal van één partner, platform of open fallbackbron;
- materiaalverwijzingen gekoppeld aan SLO-doelen;
- oefeningen of oefensjablonen;
- bronverwijzingen voor uitleg;
- metadata over licentie en toegestaan gebruik.

### 8.4 Tutorgedragsmodel

Een document waarin staat:

- wat de tutor wel en niet mag doen;
- wanneer de tutor hints geeft;
- hoe uitleg wordt opgebouwd;
- wanneer de tutor escaleert naar de leraar;
- hoe antwoorden worden gecontroleerd;
- hoe gegenereerde inhoud wordt gevalideerd;
- welke grenzen gelden voor AI-interactie met leerlingen.

### 8.5 Solid-datamodel

Een beschreven datamodel voor:

- ClassGoal;
- Assignment;
- StudentProgress;
- TutorSession;
- TeacherReport;
- ReportAuditLog.

Dit bevat voorbeeldresources in bijvoorbeeld Turtle of JSON-LD en uitgangspunten voor toegangsrechten.

### 8.6 Privacy- en transparantiemodel

Een praktisch model waarin staat:

- welke gegevens worden opgeslagen;
- waar ze worden opgeslagen;
- wie ze mag lezen;
- wie ze mag schrijven;
- wat met de leraar gedeeld wordt;
- wat privé blijft voor de leerling;
- hoe leerlingen rapportages kunnen bekijken;
- hoe toegang wordt gegeven en ingetrokken.

### 8.7 Leraardashboard of assistentsamenvatting

Een leraaroverzicht met:

- voortgang per leerling;
- leerlingen die aandacht nodig hebben;
- leerlingen die meer uitdaging aankunnen;
- veelvoorkomende misvattingen in de klas;
- voorgestelde vervolgstappen;
- links naar onderliggende, leraar-zichtbare rapportages.

### 8.8 Evaluatierapport

Een geschreven evaluatie met:

- wat werkte;
- wat niet werkte;
- welke risico's reëel bleken;
- welke risico's beheersbaar zijn;
- of Solid praktisch bruikbaar bleek;
- of SLO-koppeling voldoende waarde toevoegde;
- of een partner hier plausibel voordeel in ziet.

### 8.9 Partnergerichte demonstratie

Een korte demonstratie voor uitgevers, platforms, scholen en mogelijke publieke stakeholders:

- korte verhaallijn;
- architectuurdiagram;
- live demo of opgenomen demo;
- uitleg van de niet-concurrerende positionering;
- privacyverhaal;
- benodigde integratiepunten.

## 9. Belangrijke vragen die de pilot moet beantwoorden

### 9.1 Curriculum en SLO

1. Is de SLO-dataset concreet genoeg om deze tutor use case te ondersteunen?
2. Waar is extra interpretatie nodig tussen SLO-doelen en klassikale vaardigheden?
3. Kunnen methodedoelen van uitgevers zonder te veel handwerk gekoppeld worden aan SLO-identifiers?
4. Maakt SLO-koppeling het gedrag van de tutor beter controleerbaar en uitlegbaar?
5. Kunnen SLO-identifiers fungeren als gedeelde taal tussen planning, materiaal, tutorinteractie en rapportage?

### 9.2 Leermateriaal en partners

1. Kan echt materiaal van uitgevers of platforms worden geïntegreerd zonder het te kopiëren of ermee te concurreren?
2. Welke minimale metadata moet een partner aanleveren?
3. Versterkt de tutor het bestaande aanbod op een geloofwaardige manier?
4. Zijn er auteursrechtelijke of licentiebeperkingen die de architectuur beïnvloeden?
5. Ligt het beste integratiepunt bij een uitgever, digitaal oefenplatform of schoolomgeving?

### 9.3 Pedagogiek

1. Helpt de tutor leerlingen het gekozen rekendoel beter te begrijpen?
2. Zijn uitleg en hints geschikt voor groep 4-5?
3. Kan de tutor nuttige misvattingen herkennen, of alleen goed/fout rapporteren?
4. Is de rapportage voor de leraar bruikbaar?
5. Escaleert de tutor op het juiste moment naar de leraar?
6. Blijft de leraar duidelijk in regie?

### 9.4 Solid en datacontrole

1. Is de scheiding tussen klasworkspace, leraarpod en leerlingpod begrijpelijk?
2. Kunnen toegangsrechten veilig genoeg worden ingericht voor een onderwijsomgeving?
3. Kunnen leerlingen op een kindvriendelijke manier zien wat wordt gedeeld?
4. Maakt Solid dataportabiliteit en transparantie concreet?
5. Is Solid operationeel niet te complex voor scholen?
6. Welke gegevens moeten schoolbeheerd zijn en welke leerlinggericht?

### 9.5 Privacy en vertrouwen

1. Is het onderscheid tussen ruwe tutorsessie en leraarsamenvatting duidelijk?
2. Begrijpen leerlingen en leraren wat gedeeld wordt?
3. Is rapportage op basis van samenvattingen voldoende voor de leraar?
4. Zijn de opgeslagen gegevens minimaal genoeg voor het doel?
5. Welke toestemming, governance en DPIA-stappen zijn nodig voor een echte schoolpilot?

### 9.6 Techniek

1. Is de architectuur snel genoeg voor gebruik in de klas?
2. Werkt het systeem betrouwbaar met meerdere leerlingen tegelijk?
3. Zijn LLM-kosten beheersbaar?
4. Kunnen gegenereerde uitleg en oefeningen voldoende gevalideerd worden?
5. Kan de architectuur later met meerdere partners werken?
6. Welke onderdelen zijn geschikt om als herbruikbare open-source infrastructuur beschikbaar te maken?

## 10. Risicoregister

Aan het einde van de pilot moet elk risico worden geclassificeerd als:

- **reëel en blokkerend**;
- **reëel maar beheersbaar**;
- **niet significant binnen deze architectuur**;
- **nog onvoldoende onderzocht**.

### Risico 1: De tutor wordt gezien als vervanging van de leraar

**Zorg:** Scholen of partners kunnen denken dat de AI-tutor de leraar moet vervangen.

**Mitigatie:** Leraar kiest richting, doel en materiaal. Tutor werkt alleen binnen dat kader. Escalatie naar de leraar is expliciet onderdeel van het ontwerp.

**Eindvraag:** Begrijpen leraren en partners het systeem als ondersteuning, niet als vervanging?

### Risico 2: De pilot wordt gezien als concurrentie voor uitgevers

**Zorg:** Uitgevers kunnen denken dat Muze een eigen leermiddelenplatform wil bouwen.

**Mitigatie:** Gebruik bestaand materiaal via verwijzingen, bouw geen concurrerende contentbank, en positioneer de pilot als SLO/Solid-integratielaag.

**Eindvraag:** Ziet minimaal één partner een geloofwaardige versterking van het bestaande aanbod?

### Risico 3: SLO-data is te abstract voor tutoring

**Zorg:** SLO-doelen zijn mogelijk niet concreet genoeg voor oefeningen en feedback.

**Mitigatie:** Gebruik een tussenlaag met concrete vaardigheden tussen SLO-doelen en tutoractiviteiten.

**Eindvraag:** Kan SLO dienen als curriculumruggengraat wanneer het gecombineerd wordt met methode- en vaardigheidsmapping?

### Risico 4: Mapping naar SLO kost te veel handwerk

**Zorg:** Het koppelen van methodemateriaal aan SLO-doelen kan te arbeidsintensief zijn.

**Mitigatie:** Begin met één smalle rekenscope en test semi-automatische mapping.

**Eindvraag:** Wat is een realistische inschatting van de mappinginspanning per lesblok of leerdoel?

### Risico 5: AI geeft onjuiste of verwarrende uitleg

**Zorg:** De tutor kan verkeerde strategieën aanleren of hallucineren.

**Mitigatie:** Beperk het domein, gebruik gecontroleerde antwoordmodellen, goedgekeurde voorbeelden en escalatie naar de leraar.

**Eindvraag:** Zijn fouten zeldzaam en beheersbaar genoeg voor een begeleide pilot?

### Risico 6: Rapportage verandert in surveillance

**Zorg:** Te gedetailleerde logs kunnen vertrouwen ondermijnen.

**Mitigatie:** Ruwe tutorsessies blijven standaard privé. De leraar krijgt alleen pedagogische samenvattingen. De leerling kan zien wat gedeeld wordt.

**Eindvraag:** Is samenvattende rapportage nuttig genoeg voor de leraar en transparant genoeg voor de leerling?

### Risico 7: Leerlingen begrijpen datadeling onvoldoende

**Zorg:** Leerlingen in groep 4-5 begrijpen mogelijk niet goed wat met de leraar gedeeld wordt.

**Mitigatie:** Gebruik eenvoudige taal, visuele aanduidingen en een apart scherm "Dit ziet je leraar".

**Eindvraag:** Kan transparantie op deze leeftijd betekenisvol genoeg worden vormgegeven?

### Risico 8: Solid-toegangsbeheer is te complex

**Zorg:** Rechten op pods en resources kunnen lastig te beheren of te debuggen zijn.

**Mitigatie:** Gebruik vaste permission templates en een klein aantal datatypes.

**Eindvraag:** Is Solid operationeel bruikbaar voor een schoolpilot, of is een beheerde school-Solidomgeving nodig?

### Risico 9: Leerlingpods botsen met schoolverantwoordelijkheid

**Zorg:** Sommige gegevens zijn officiële onderwijsadministratie, andere zijn persoonlijke leerdata.

**Mitigatie:** Gebruik een school/klasworkspace voor officiële planning en leerlingpods voor individuele tutorrecords.

**Eindvraag:** Welke gegevens horen bij school, leraar, leerling of gedeelde context?

### Risico 10: Privacy- en juridische eisen worden onderschat

**Zorg:** Minderjarigen, AI en leerdata vragen serieuze governance.

**Mitigatie:** Start als prototype. Betrek privacy officer of functionaris gegevensbescherming vóór gebruik met echte leerlingen. Werk volgens dataminimalisatie en doelbinding.

**Eindvraag:** Welke DPIA- en toestemmingsstappen zijn nodig voor live gebruik?

### Risico 11: De tutor is pedagogisch niet nuttig

**Zorg:** Het systeem kan technisch werken zonder leerwaarde te hebben.

**Mitigatie:** Laat leraren de kwaliteit van hints, rapportages en signalen beoordelen. Test op één smal rekendoel.

**Eindvraag:** Zouden leraren dit daadwerkelijk gebruiken, en zien ze leerwaarde voor leerlingen?

### Risico 12: Kosten of latency van AI zijn te hoog

**Zorg:** LLM-gebruik kan te duur of te traag zijn voor klassikaal gebruik.

**Mitigatie:** Cache uitleg, genereer oefeningen waar mogelijk deterministisch, en gebruik AI vooral voor diagnose en uitleg.

**Eindvraag:** Wat zijn de geschatte kosten per leerling per week, en waar liggen optimalisatiepunten?

## 11. Succescriteria

De pilot is geslaagd als kan worden aangetoond dat:

1. Een leraar een SLO-gekoppeld leerdoel en materiaal kan kiezen.
2. Een leerling dit doel individueel kan oefenen met nuttige AI-ondersteuning.
3. De tutor een bruikbare samenvatting voor de leraar kan maken.
4. De leerling kan zien wat met de leraar gedeeld wordt.
5. Ruwe tutorsessies en leraarrapportages duidelijk gescheiden zijn.
6. Solid-rechten aantoonbaar waarde toevoegen.
7. Een uitgever of platform ziet hoe dit hun aanbod kan versterken.
8. De belangrijkste risico's voldoende geclassificeerd zijn om een vervolgkeuze te maken.

De pilot hoeft nog geen grootschalige leerwinst te bewijzen. Het doel is om te bewijzen of de architectuur, positionering, datamodellen en pedagogische loop geloofwaardig zijn.

## 12. Aanbevolen fasering

### Fase 1: Verkenning en partnerafstemming

Duur: 2-4 weken.

Activiteiten:

- exacte rekenscope kiezen;
- partner- of fallbackmateriaal selecteren;
- eerste SLO-mapping maken;
- tutorgrenzen definiëren;
- Solid-datacontracten ontwerpen;
- privacyuitgangspunten toetsen.

Deliverables:

- definitieve pilotscope;
- partnerintegratienotitie;
- eerste SLO-mapping;
- risicoregister versie 1.

### Fase 2: Prototypebouw

Duur: 4-8 weken.

Activiteiten:

- klasworkspace bouwen;
- leerlingpodmodel bouwen;
- tutorloop bouwen;
- rapportageflow bouwen;
- leerlingtransparantiescherm bouwen;
- eerste materiaalset integreren;
- dashboardoverzicht maken.

Deliverables:

- werkend prototype;
- voorbeelddata;
- demoscenario;
- technische architectuurnotitie.

### Fase 3: Expertreview

Duur: 2-4 weken.

Activiteiten:

- review door leraren;
- review door uitgever/platform;
- privacyreview;
- technische review;
- toetsing van gegenereerde uitleg en rapportages.

Deliverables:

- reviewbevindingen;
- verbeterde prototypeversie;
- bijgewerkt risicoregister.

### Fase 4: Voorbereiding op kleine begeleide praktijkpilot

Duur: 2-4 weken.

Activiteiten:

- bepalen of live gebruik met leerlingen verantwoord is;
- consent- en governancedocumentatie voorbereiden;
- input voor DPIA verzamelen;
- observatieprotocol opstellen;
- handmatige fallbackprocedure uitwerken.

Deliverables:

- go/no-go-advies;
- pilotevaluatierapport;
- plan voor vervolgtraject.

## 13. Eindresultaat van de pilot

Aan het einde moet Muze kunnen beantwoorden:

> Is er een geloofwaardig pad naar een door de leraar aangestuurde, uitgeverversterkende AI-tutor voor Nederlands primair rekenonderwijs, gebaseerd op SLO-curriculumdata en Solid-gebaseerde controle over leerlingdata?

De gewenste uitkomst is niet per se een af product, maar een duidelijke beslissing:

- **Doorgaan**, omdat SLO-mapping, Solid-opslag, leraarregie en partnerversterking op kleine schaal werken.
- **Doorgaan met aanpassingen**, omdat sommige risico's reëel maar beheersbaar zijn.
- **Stoppen of pivoteren**, omdat architectuur, pedagogiek, partnerfit of privacy onvoldoende werkt.

De kern van de pilot is dus niet:

> "AI geeft rekenles."

Maar:

> **Een door de leraar aangestuurde ondersteuningslaag die bestaand leermateriaal koppelt aan SLO-doelen, individuele leerlingen helpt een smal rekendoel beter te begrijpen, leergegevens opslaat in een Solid-gebaseerde omgeving, en alleen transparante pedagogische samenvattingen terugkoppelt aan de leraar.**
