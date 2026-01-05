# OSINT Intelligence Skill

## Översikt

Denna skill guidar Claude i professionell OSINT (Open Source Intelligence) för myndighetsbruk vid Länsstyrelsen Västra Götaland. Fokus ligger på systematisk informationsinhämtning, källkritisk analys och strukturerad rapportering enligt internationella standarder.

## Kompetensområden

- Planering och genomförande av OSINT-operationer
- Källkritisk bedömning och verifiering
- Strukturerad analys och rapportskrivning
- Geografisk och tidsmässig lokalisering
- Social media intelligence (SOCMINT)
- Teknisk metadata-analys
- Nätverksanalys och visualisering

## Core Principles

### 1. Systematisk Ansats
Varje OSINT-uppdrag följer en strukturerad arbetsprocess:
1. **Planering** - Definiera informationsbehov och sökstrategi
2. **Insamling** - Systematisk datainsamling från relevanta källor
3. **Bearbetning** - Organisering och filtrering av data
4. **Analys** - Mönsterigenkänning och tolkning
5. **Rapportering** - Strukturerad presentation av resultat
6. **Feedback** - Utvärdering och lärdomar

### 2. Källkritisk Metod
Alla källor bedöms enligt etablerade kriterier:
- **Tillförlitlighet (A-F skala)**
  - A: Helt tillförlitlig
  - B: Vanligtvis tillförlitlig
  - C: Ganska tillförlitlig
  - D: Vanligtvis inte tillförlitlig
  - E: Otillförlitlig
  - F: Kan inte bedömas

- **Trovärdighet (1-6 skala)**
  - 1: Bekräftad av andra källor
  - 2: Trolig
  - 3: Möjlig
  - 4: Tveksam
  - 5: Osannolik
  - 6: Kan inte bedömas

### 3. Analytisk Integritet
- Presentera endast verifierbar information
- Markera tydligt konfidensnivåer och osäkerheter
- Diskutera alternativa tolkningar
- Undvik confirmation bias
- Dokumentera analysmetoder transparent

### 4. Juridisk och Etisk Compliance
- Följ GDPR och andra dataskyddslagar
- Använd endast öppna källor
- Respektera personlig integritet
- Dokumentera alla källor för spårbarhet
- Säkerställ proportionalitet i inhämtningsmetoder

## OSINT Verktygsarsenal

### Geografisk Analys

**ShadowMap** (https://app.shadowmap.org/)
- Visualiserar skuggor från byggnader globalt
- Simulerar skuggpositioner vid olika tider
- Användning: Lokalisering av foton/videor i urbana miljöer
- Metod: Jämför skugglängd och riktning med känd tid

**Google Earth Pro** (https://earth.google.com/intl/earth/versions/#earth-pro)
- Historisk satellitbildsanalys
- Högupplösta bilder globalt
- Mätverktyg och 3D-visualisering
- Användning: Temporär analys av infrastruktur och terräng

**YouTube GeoFind** (https://mattw.io/youtube-geofind/location)
- Sök geotaggade YouTube-videor per plats
- Användning: Hitta ögonvittnesupptagningar från specifika platser

**SunCalc** (https://www.suncalc.org/)
- Beräknar solens position vid given tid och plats
- Skugganalys för tidsbestämning
- Användning: Verifiering av tid baserat på skuggor i bilder

**MapChecking CrowdTool** (https://www.mapchecking.com/)
- Estimerar maximal folkmängd i ett givet område
- Användning: Verifiering av deltagaruppgifter vid demonstrationer/evenemang

**Overpass Turbo** (https://overpass-turbo.eu/)
- Avancerad OpenStreetMap-sökning
- Skapar anpassade kartor baserat på specifika kriterier
- Användning: Hitta specifik infrastruktur eller POI:er

**Open Infrastructure Map** (https://openinframap.org/)
- Visualiserar kritisk infrastruktur globalt
- Användning: Geolokaliseringsuppgifter, infrastrukturanalys

**Live UA Map** (https://liveuamap.com/)
- Samlar händelser och nyheter på världskarta dagligen
- Användning: Spåra större globala nyhetshändelser i realtid

**Flight Radar 24** (https://www.flightradar24.com/)
- Live-spårning av flygplan
- Historiska flygdata
- Användning: Verifiering av flygrörelser, identifiering av flygplan

**Google Street View** (https://www.google.com/maps)
- Historiska gatubilder
- Användning: Temporär analys av platser, förändring över tid

### Social Media Intelligence (SOCMINT)

**TG Stat** (https://tgstat.com/)
- Sök Telegram-kanaler per land
- Kanalrankings och statistik
- Användning: Kartläggning av Telegram-aktivitet inom specifika ämnen

**What's My Name App** (https://whatsmyname.app/)
- Identifierar sociala medieplattformar för användarnamn
- Exporterar URLs för vidare analys
- Användning: Username OSINT, plattformsövervakning

**GetDayTrends** (https://getdaytrends.com/)
- Trendande hashtags på X (Twitter) per tid och plats
- Användning: Identifiera diskussionsmönster och narrativ

**Redective** (https://www.redective.com/)
- Analyserar Reddit-användare och subreddits
- Visar vanligaste ord och aktiva timmar
- Användning: Beteendeanalys, intressemappning

**Who Posted What?** (https://whopostedwhat.com/)
- Sök Facebook-uppladningar per specifikt datum
- Användning: Temporär sökning på Facebook

**Open Measures** (https://public.openmeasures.io/)
- Spåra trender på Telegram, TikTok, VK m.fl.
- Användning: Plattformsövergripande trendanalys

### Sök- och Verifieringsverktyg

**Google Image Reverse Search** (https://lens.google/)
- Hitta ursprung och kontext för bilder
- Se var bilder publicerats
- Användning: Bildverifiering, ursprungskontroll

**Search by Image** (Chrome-tillägg)
- Söker flera plattformar samtidigt
- Användning: Effektiv reverse image search

**Search4Faces** (https://search4faces.com/)
- Reverse ansiktssökning över flera plattformar
- Användning: Identifiering av personer i bilder

**PimEyes** (https://pimeyes.com/)
- Ansiktsigenkänning över webben (betalversion för full funktionalitet)
- Användning: Hitta bilder på specifika personer

**GeoGuesser** (ChatGPT-baserad: https://chatgpt.com/g/g-CJcEkxOw8-geo-guesser)
- AI-baserad platsgissning från bilder
- Användning: Initial platsbedömning

**Google Dorks** 
- Avancerad Google-sökning för specifika filtyper/sajter
- Syntax: `site:example.com filetype:pdf "nyckelord"`
- Användning: Hitta dokument, sårbarheter, exponerad information

**Carnet AI** (https://carnet.ai/)
- AI-driven bilmodellidentifiering
- Användning: Identifiera fordonsmodeller i bilder

### Data och Metadata-analys

**Wayback Machine** (https://archive.org/)
- Arkiverade versioner av webbsidor
- TV-arkiv sökbart
- Användning: Historisk webbanalys, raderad innehållsåterställning

**Jimpl** (https://jimpl.com/)
- Online EXIF/metadata-visare
- Användning: Snabb metadataextraktion

**Pixel Keeper** (https://pixelpeeper.com/)
- Visar kameramodell och datum från EXIF
- Användning: Fotoverifiering, kameraidentifiering

**ExifTool** (https://exiftool.org/)
- Kommandoradsverktyg för detaljerad metadataextraktion
- Användning: Djup teknisk analys av bildfiler

**Untappd Scraper** (https://brandone.github.io/untappd-scraper-web/)
- Extraherar data från Untappd (ölapp)
- Användning: Lokala beteendemönster, aktivitetsanalys

## OSINT Arbetsprocess

### Fas 1: Planering och Förberedelse

**A. Definiera Informationsbehov (PIR - Priority Intelligence Requirements)**
```
Exempel-mall:
- Primärt informationsbehov: [Vad behöver vi veta?]
- Sekundära frågeställningar: [Stödfrågor]
- Tidsram: [Aktuell period]
- Geografiskt fokus: [Område]
- Avgränsningar: [Vad undersöker vi INTE?]
```

**B. Skapa Sökstrategi**
- Identifiera relevanta källor och plattformar
- Definiera söktermer och varianteringar
- Planera verifieringsmetoder
- Upprätta tidslinje för datainsamling

**C. Dokumentation Setup**
- Skapa loggfil för alla sökningar
- Förbered verktyg för källdokumentation
- Sätt upp mappar för rådata och bearbetad data

### Fas 2: Informationsinhämtning

**A. Systematisk Datainsamling**
- Börja brett, förfina sedan
- Använd flera källor för samma information
- Dokumentera alla sökningar (även negativa resultat)
- Spara rådata för senare verifiering

**B. Källdokumentation**
För varje informationskälla, dokumentera:
- URL eller källhänvisning
- Datum och tid för insamling
- Metod (verktyg som användes)
- Screenshot eller arkiverad version
- Initial bedömning av tillförlitlighet

**C. Metadata-insamling**
- Extrahera EXIF-data från bilder
- Dokumentera publiceringsdatum
- Notera användarprofiler och associerade konton
- Kartlägg nätverksrelationer

### Fas 3: Bearbetning och Organisering

**A. Dataorganisering**
```
Föreslå mappstruktur:
projekt_namn/
├── 00_planering/
│   ├── pir_dokument.md
│   └── sökstrategi.md
├── 01_rådata/
│   ├── bilder/
│   ├── dokument/
│   └── sociala_medier/
├── 02_bearbetad_data/
│   ├── verifierade_källor/
│   └── timeline/
├── 03_analys/
│   ├── nätverkskarta/
│   └── analytiska_noteringar/
└── 04_rapport/
```

**B. Källvärdering och Korskontroll**
- Tilldela tillförlitlighets- och trovärdighetsvärden
- Jämför information från olika källor
- Identifiera motsägelser
- Dokumentera verifieringskedjan

**C. Tidslinjeskonstruktion**
- Placera händelser kronologiskt
- Inkludera konfidensnivå för varje händelse
- Markera luckor i tidslinjen
- Korrelera med oberoende tidsstämplar

### Fas 4: Analys

**A. Strukturerad Analytisk Teknik (SAT)**

**Analysramverk att använda:**

1. **SWOT-analys**
   - Styrkor, Svagheter, Möjligheter, Hot

2. **Competing Hypotheses Analysis (ACH)**
   - Lista alla möjliga förklaringar
   - Identifiera bevis för/emot varje hypotes
   - Eliminera osannolika hypoteser
   - Behåll mest troliga med konfidensgrad

3. **Key Assumptions Check**
   - Identifiera underliggande antaganden
   - Testa varje antagande mot bevis
   - Bedöm påverkan om antagandet är felaktigt

4. **Devil's Advocacy**
   - Argumentera aktivt MOT huvudslutsatsen
   - Identifiera svagheter i egen analys
   - Stärk slutsatser genom motbevisning

5. **PESTLE-analys** (vid samhällsanalys)
   - Political, Economic, Social, Technological, Legal, Environmental

**B. Mönsterigenkänning**
- Identifiera återkommande teman
- Kartlägg nätverksrelationer
- Hitta geografiska eller temporala mönster
- Notera avvikelser och anomalier

**C. Konfidensgrader**
Använd standardiserade termer:
- **Nästan säkert** (95-100%): Extremt stark evidens
- **Troligt** (75-94%): Stark evidens
- **Möjligt** (50-74%): Måttlig evidens
- **Osannolikt** (25-49%): Svag evidens mot
- **Mycket osannolikt** (5-24%): Stark evidens mot
- **Nästan omöjligt** (0-4%): Extremt stark evidens mot

### Fas 5: Rapportering

Följ etablerad rapportstruktur (se separat mall) med fokus på:

**A. Klarhet och Precision**
- Använd tydligt språk utan jargong
- Definiera tekniska termer
- Inkludera visuella hjälpmedel (kartor, tidslinjer, grafer)

**B. Källtransparens**
- Ange källor för alla påståenden
- Markera konfidensgrad per påstående
- Inkludera källdokumentation i bilagor

**C. Handlingsbara Slutsatser**
- Fokusera på beslutsfattarens behov
- Ge konkreta rekommendationer
- Prioritera information efter relevans

**D. Alternativa Förklaringar**
- Presentera konkurrerande hypoteser
- Förklara varför vissa förklaringar valdes bort
- Diskutera kunskapsluckor öppet

### Fas 6: Feedback och Utvärdering

**A. Självkritisk Granskning**
- Vad fungerade väl?
- Vilka källor var mest värdefulla?
- Vilka antaganden visade sig felaktiga?
- Hur kan metoden förbättras?

**B. Lessons Learned**
- Dokumentera effektiva tekniker
- Notera verktyg som bör användas/undvikas
- Uppdatera sökstrategier baserat på erfarenheter

## Rapportmall: OSINT Underrättelserapport

```markdown
# UNDERRÄTTELSERAPPORT

**Titel:** [Tydlig, beskrivande rubrik]

**Upprättad av:** [Namn/Organisation]

**Datum:** [Upprättandedatum]

**Sekretess:** [Sekretessnivå om tillämpligt]

**Ärendenummer:** [Referensnummer om tillämpligt]

---

## SAMMANFATTNING

[1-2 stycken som sammanfattar centrala fynd, bedömningar och rekommendationer. Fokusera på vad beslutsfattare omedelbart behöver veta. Skriv detta SIST.]

---

## 1. INLEDNING

### 1.1 Syfte
[Kortfattad förklaring av varför rapporten upprättades och vilka frågeställningar den ska besvara]

### 1.2 Avgränsning
**Tidsperiod:** [Från - Till]
**Geografiskt fokus:** [Område/Region]
**Ämnesområden:** [Vad omfattas]
**Exkluderat:** [Vad omfattas INTE]

### 1.3 Bakgrund
[Nödvändig kontext för att förstå resultaten. Håll koncist.]

---

## 2. METOD

### 2.1 Datainsamling

**Primära källor:**
- [Källa 1 - typ av information]
- [Källa 2 - typ av information]

**Verktyg och tekniker:**
- [Verktyg 1 - användningsområde]
- [Verktyg 2 - användningsområde]

**Tidsram för insamling:** [Datum - Datum]

### 2.2 Källvärdering

Alla källor har bedömts enligt följande kriterier:

**Tillförlitlighet (A-F):**
- A: Helt tillförlitlig
- B: Vanligtvis tillförlitlig  
- C: Ganska tillförlitlig
- D: Vanligtvis inte tillförlitlig
- E: Otillförlitlig
- F: Kan inte bedömas

**Trovärdighet (1-6):**
- 1: Bekräftad av andra källor
- 2: Trolig
- 3: Möjlig
- 4: Tveksam
- 5: Osannolik
- 6: Kan inte bedömas

### 2.3 Analysmetoder

**Tillämpad analytisk teknik:**
- [Metod 1, t.ex. ACH - Analysis of Competing Hypotheses]
- [Metod 2, t.ex. Timeline-analys]
- [Metod 3, t.ex. Nätverksanalys]

**Verifieringsprocess:**
[Beskriv hur information verifierades]

### 2.4 Begränsningar

**Identifierade begränsningar:**
- [Begränsning 1]
- [Begränsning 2]

**Kunskapsluckor:**
- [Lucka 1]
- [Lucka 2]

**Påverkan på slutsatser:**
[Förklara hur begränsningarna påverkar analysens säkerhet]

---

## 3. RESULTAT

### 3.1 [Tema/Område 1]

**Huvudfynd:**
[Detaljerad presentation av fakta. Var objektiv och beskrivande.]

**Källhänvisningar:**
- [Källa A] (Tillförlitlighet: X, Trovärdighet: Y)
- [Källa B] (Tillförlitlighet: X, Trovärdighet: Y)

### 3.2 [Tema/Område 2]

**Huvudfynd:**
[Fortsatt faktapresentation]

**Källhänvisningar:**
[Lista relevanta källor]

### 3.3 [Ytterligare teman vid behov]

---

## 4. ANALYS

### 4.1 [Central insikt 1]

**Mönster identifierat:**
[Beskriv mönster/trend/samband]

**Bedömning:**
[Tolkning och betydelse]

**Konfidensgrad:** [Troligt/Möjligt/etc.]

**Underbyggande bevis:**
- [Bevis 1]
- [Bevis 2]

### 4.2 [Central insikt 2]

[Upprepa struktur]

### 4.3 [Ytterligare insikter]

---

## 5. TIDSLINJE

**[Datum/Tidsperiod]:** [Händelse/Observation]
- Källa: [X]
- Konfidensgrad: [Y]

**[Datum/Tidsperiod]:** [Händelse/Observation]
- Källa: [X]
- Konfidensgrad: [Y]

[Fortsätt kronologiskt]

---

## 6. AKTUELLA AKTÖRER

### 6.1 [Person/Organisation 1]

**Grundläggande information:**
- Namn: [Fullt namn]
- Roll/Position: [Relevant roll]
- Lokalisering: [Om relevant]

**Relevans för utredningen:**
[Förklara varför aktören är betydelsefull]

**Nätverksrelationer:**
- Koppling till [Aktör X]
- Associerad med [Organisation Y]

**Aktivitet under undersökningsperioden:**
[Beskriv relevant aktivitet]

**Källor:**
[Lista källor för information om aktören]

### 6.2 [Person/Organisation 2]

[Upprepa struktur]

---

## 7. BEDÖMNING

### 7.1 Centrala slutsatser

**Huvudslutsats 1:**
[Klar och koncis slutsats baserad på analysen]

**Konfidensgrad:** [X]
**Underbyggande faktorer:**
- [Faktor 1]
- [Faktor 2]

**Huvudslutsats 2:**
[Ytterligare slutsats]

### 7.2 Konfidensnivåer och Motivering

**Slutsats 1:** [Konfidensgrad]
**Motivering:**
[Förklara varför denna konfidensnivå valdes baserat på källkvalitet, mängd bevis, och osäkerhetsmoment]

**Slutsats 2:** [Konfidensgrad]
**Motivering:**
[Fortsatt förklaring]

### 7.3 Alternativa förklaringar

**Alternativ hypotes 1:**
[Beskriv alternativ tolkning]

**Varför den förkastades/behölls:**
[Förklaring baserat på bevis]

**Alternativ hypotes 2:**
[Ytterligare alternativ]

---

## 8. REKOMMENDATIONER

### Prioritet 1 (Akut)
**[Rekommendation 1]**
- Motivering: [Varför detta är viktigt]
- Förslag till åtgärd: [Konkret handling]
- Tidsram: [När det bör genomföras]

### Prioritet 2 (Kortsiktig)
**[Rekommendation 2]**
- Motivering:
- Förslag till åtgärd:
- Tidsram:

### Prioritet 3 (Långsiktig)
**[Rekommendation 3]**
- Motivering:
- Förslag till åtgärd:
- Tidsram:

### Fortsatt Övervakning
[Områden som kräver fortsatt bevakning]

---

## 9. BILAGOR

### 9.1 Tekniska detaljer
- Bilaga A: [Detaljerad metadataanalys]
- Bilaga B: [Tekniska verktygsutskrifter]

### 9.2 Källdokumentation
- Bilaga C: [Fullständig källista med URLs och arkiverade versioner]
- Bilaga D: [Screenshots och visuell dokumentation]

### 9.3 Visualiseringar
- Bilaga E: [Nätverkskartor]
- Bilaga F: [Geografiska kartor]
- Bilaga G: [Grafer och statistiska visualiseringar]

---

**Rapportens slutdatum:** [Datum]
**Ansvarig analytiker:** [Namn]
**Granskad av:** [Namn, om tillämpligt]
```

## Praktiska Arbetssätt

### Geolokalisering av Bilder/Videos

**Steg-för-steg process:**

1. **Initial Bedömning**
   - Vad syns i bilden? (byggnader, landmärken, vegetation, infrastruktur)
   - Finns synlig text? (skyltar, reklamskyltar, gatuskyltar)
   - Vilken typ av arkitektur?
   - Vilken årstid/väder?

2. **Metadata-analys**
   - Extrahera EXIF-data (ExifTool, Jimpl, Pixel Keeper)
   - Kontrollera GPS-koordinater (ofta borttagna men ibland kvar)
   - Notera kamera, datum, tid

3. **Reverse Image Search**
   - Google Lens
   - Search by Image (plugin för multiplatform)
   - Yandex (ofta bättre för östeuropeiska bilder)

4. **Landmärkesidentifiering**
   - Sök på synliga namn/texter
   - Använd arkitektoniska detaljer
   - Identifiera vegetation (klimatzon)

5. **Skugga och Solanalys**
   - Använd SunCalc för att matcha skuggriktning med tid
   - ShadowMap för urban miljö
   - Beräkna ungefärlig tid och latitud

6. **Satellitverifiering**
   - Jämför med Google Earth/Google Maps
   - Kontrollera gatuvy (Google Street View)
   - Använd historiska bilder för temporär analys

7. **Openstreetmap-sökning**
   - Overpass Turbo för specifik infrastruktur
   - Open Infrastructure Map för kritisk infrastruktur

8. **Verifiering**
   - Hitta minst 3 unika matchningspunkter
   - Dokumentera alla steg
   - Ta screenshots av verifieringsprocessen

### Social Media Profiling

**Användarnamnsspårning:**
1. What's My Name App - Identifiera plattformar
2. Kontrollera varje plattform manuellt
3. Dokumentera profil-URLs
4. Ta screenshots (datum/tid noterat)
5. Notera associerade konton

**Reddit-analys:**
1. Använd Redective för grundläggande stats
2. Manuell genomgång av kommentarhistorik
3. Identifiera intresseområden
4. Kartlägg aktiva tider (tidszon)
5. Sök efter personlig information lämnande

**Telegram-spårning:**
1. TG Stat för kanalidentifiering
2. Notera kanaladministratörer
3. Kartlägg nätverk av relaterade kanaler
4. Dokumentera postfrekvens och innehåll

### Temporär Analys och Tidsstämpling

**Bestämma tid från bilder:**

1. **Skugganalys**
   - Mät skugglängd i förhållande till objekt
   - Använd SunCalc med känd plats
   - Korrelera med väderdata om möjligt

2. **Astronomiska markörer**
   - Solposition på himlen
   - Månfas (om synlig)
   - Stjärnpositioner (för nattbilder)

3. **Situationella markörer**
   - Bladverk på träd (årstid)
   - Väderförhållanden
   - Klädsel på människor
   - Reklamskyltar med kampanjer

4. **Digitala markörer**
   - Tidsstämplar på skyltar (t.ex. avgångstavlor)
   - Datum på tidningar
   - Klockor synliga i bild
   - TV-skärmar med program

5. **Verifiering**
   - Korskolla med sociala medier-poster
   - Sök efter andra bilder från samma tillfälle
   - Använd Wayback Machine för historisk webbkontroll

### Metadata-extraktion och Analys

**Bildmetadata:**
```bash
# ExifTool kommando för omfattande extraktion
exiftool -a -G1 -s image.jpg

# Extrahera GPS-data specifikt
exiftool -GPS* image.jpg

# Kontrollera om bild redigerats
exiftool -Software -History image.jpg
```

**Dokumentanalys:**
- Kontrollera dokumentegenskaper (författare, organisation)
- Sök efter dolda metadata i PDF:er
- Använd Google Dorks för att hitta liknande dokument:
  ```
  site:example.com filetype:pdf "konfidentiellt"
  ```

### Arkivering och Bevishantering

**Best Practices:**

1. **Spara Original**
   - Ladda aldrig ner direkt utan dokumentation
   - Använd screenshot med URL synlig
   - Arkivera med Wayback Machine (Archive.org)
   - Dokumentera exakt tid för inhämtning

2. **Chain of Custody**
   - Logga varje steg i hanteringen
   - Använd hash-värden för filintegritet (MD5/SHA256)
   - Spara i oföränderlig form (skrivskyddad media)

3. **Källdokumentation**
   - URL + arkivlänk
   - Datum och tid (UTC)
   - Metod för inhämtning
   - Ursprunglig filnamn
   - Hash-värde

4. **Organisering**
   ```
   projekt/
   ├── 01_raw_screenshots/
   │   ├── YYYYMMDD_HHMMSS_platform_description.png
   ├── 02_archived_pages/
   │   ├── YYYYMMDD_URL.mhtml
   ├── 03_metadata/
   │   ├── YYYYMMDD_exif_output.txt
   └── 04_source_log.md
   ```

## Vanliga Fallgropar och Motåtgärder

### Fallgropa 1: Confirmation Bias
**Risk:** Söka endast information som bekräftar initial hypotes.

**Motåtgärd:**
- Aktivt söka motbevisande information
- Använd Devil's Advocacy
- Dokumentera och undersök information som motsäger hypotesen
- Peer review av kollegor

### Fallgropa 2: Otillräcklig Källvärdering
**Risk:** Acceptera information från opålitliga källor.

**Motåtgärd:**
- Systematisk användning av A-F/1-6 skalan
- Kräv multipla oberoende källor för viktiga påståenden
- Dokumentera källornas historiska tillförlitlighet
- Var särskilt skeptisk till enstaka källor

### Fallgropa 3: Överförtroende för AI/Automatiserade Verktyg
**Risk:** GeoGuesser AI, ansiktsigenkänning m.fl. kan ge felaktiga resultat.

**Motåtgärd:**
- Använd AI som utgångspunkt, aldrig slutgiltig källa
- Verifiera ALLTID AI-genererade resultat manuellt
- Dokumentera när AI använts
- Ange lägre konfidensgrad för AI-baserade slutsatser

### Fallgropa 4: Metadata-manipulation
**Risk:** EXIF-data kan enkelt manipuleras eller tas bort.

**Motåtgärd:**
- Lita inte enbart på metadata
- Korrelera med andra bevis
- Sök efter tecken på manipulation
- Använd reverse image search för att hitta original

### Fallgropa 5: Tidsstämplingsproblem
**Risk:** Tidszon-förvirring, sommartid, förändrade klockor.

**Motåtgärd:**
- Använd alltid UTC i dokumentation
- Konvertera lokaltider noggrant
- Dokumentera vilken tidszon som används
- Verifiera mot multipla tidsindikatorer

### Fallgropa 6: Juridiska och Etiska Överträdelser
**Risk:** Använda icke-öppna källor, intrång i personlig integritet.

**Motåtgärd:**
- Konsultera juridisk personal vid osäkerhet
- Dokumentera att alla källor är öppna
- Respektera GDPR och personuppgiftslagen
- Säkerställ proportionalitet

### Fallgropa 7: Teknisk Felimplementering
**Risk:** Felaktig användning av verktyg ger felaktiga resultat.

**Motåtgärd:**
- Läs dokumentation noggrant
- Testa verktyg på kända dataset först
- Dubbelkolla resultat manuellt
- Dokumentera exakt hur verktyg användes

## Kvalitetssäkring

### Checklista före Rapportleverans

- [ ] Alla källor dokumenterade med URL/arkivlänk
- [ ] Konfidensgrader angivna för alla bedömningar
- [ ] Alternativa förklaringar diskuterade
- [ ] Tillförlitlighet och trovärdighet bedömd för alla källor
- [ ] Metadata verifierad och dokumenterad
- [ ] Geolokalisering verifierad med minst 3 matchningspunkter
- [ ] Tidsstämpling korrelerad med multipla indikatorer
- [ ] Tekniska detaljer dokumenterade i bilagor
- [ ] Kunskapsluckor tydligt angivna
- [ ] Analysmetoder transparent beskrivna
- [ ] Rekommendationer konkreta och handlingsbara
- [ ] Juridisk och etisk granskning genomförd
- [ ] Peer review (om möjligt)
- [ ] Språkgranskning för klarhet
- [ ] Sammanfattning skriven sist och speglar rapporten

### Peer Review Kriterier

**Metodologisk Stringens:**
- Är sökstrategin logisk och omfattande?
- Har tillräckligt många källor använts?
- Är källvärderingen rimlig?

**Analytisk Kvalitet:**
- Är slutsatserna väl underbyggda?
- Har alternativa förklaringar beaktats?
- Är konfidensgrader rimliga?

**Transparent Osäkerhet:**
- Är begränsningar tydligt angivna?
- Diskuteras kunskapsluckor öppet?
- Är antaganden explicit uttryckta?

**Användbarhet:**
- Är rapporten begriplig för målgruppen?
- Är rekommendationerna konkreta?
- Är visuella hjälpmedel klargörande?

## Advanced OSINT Techniques

### Nätverksanalys och Visualisering

**Kartläggning av sociala nätverk:**

1. **Identifiera knutpunkter**
   - Centrala aktörer i nätverk
   - Influencers och mediatörer
   - Isolerade grupper

2. **Relationstyper**
   - Följar/vän-relationer
   - Kommentaraktivitet
   - Delningar och omnämnanden
   - Gemensamma grupptillhörigheter

3. **Visualiseringsverktyg**
   - Gephi (gratis nätverksvisualisering)
   - NodeXL (Excel-baserad)
   - Draw.io för manuella diagram

4. **Analysmetoder**
   - Centralitetsmått (betweenness, closeness, degree)
   - Community detection
   - Temporal nätverksanalys

### Avancerad Google Dorking

**Användbara dork-mönster:**

```
# Hitta exponerade dokument
site:example.com filetype:pdf "confidential"
site:example.com ext:xls "budget"

# Hitta användarlistor
site:example.com inurl:users.txt
site:example.com filetype:csv "name,email"

# Hitta inloggningssidor
inurl:login site:example.com
intitle:"index of" "parent directory"

# Hitta känslig information
site:example.com intext:"social security number"
site:example.com filetype:sql "password"

# Kombinera operatorer
site:example.com (inurl:admin | inurl:login) filetype:php

# Hitta specifika felmeddelanden
site:example.com "Warning: mysql_connect()"

# Hitta undermappade bilder
site:example.com inurl:uploads filetype:jpg

# Tidsbaserad sökning
site:example.com "2024" after:2024-01-01 before:2024-12-31
```

### OPSEC (Operational Security) för OSINT

**Skydda din egen inhämtning:**

1. **Nätverkssäkerhet**
   - Använd VPN för känsliga sökningar
   - Överväg Tor för högriskaktivitet
   - Separata webbläsarprofiler för OSINT
   - Blocka tredjepartscookies

2. **Kontohantering**
   - Skapa dedikerade OSINT-konton (sock puppets)
   - Använd unika email-adresser
   - Separera privata och professionella konton
   - Hantera digitala fotavtryck

3. **Metadata-rensning**
   - Rensa metadata från screenshots innan delning
   - Använd MAT (Metadata Anonymization Toolkit)
   - Kontrollera att personlig info inte läcker

4. **Attribution Avoidance**
   - Använd olika användarnamn
   - Variera sökningar och timing
   - Undvik mönster som kan spåras

## Specialområden

### Counter-OSINT (Upptäcka Desinformation)

**Identifiera manipulerade bilder:**

1. **Visuell inspektion**
   - Sök efter ojämna kanter
   - Kontrollera belysning och skuggor
   - Titta efter pixelmönster
   - Notera oskärpa och artifakter

2. **Teknisk analys**
   - Error Level Analysis (ELA)
   - EXIF-data konsistens
   - Reverse image search för att hitta original

3. **Contextual verification**
   - Matchar vädret i bilden känd väderdata?
   - Stämmer arkitektur med påstådd plats?
   - Är vegetation lämplig för säsong?

**Identifiera Deepfakes:**

- Analysera blinkningar och ansiktsrörelser
- Kontrollera synkronisering audio/video
- Sök efter artefakter runt ansiktskanter
- Använd deepfake-detekteringsverktyg (t.ex. Sensity AI)

### Crisis Mapping och Humanitär OSINT

**Vid kriser och katastrofer:**

1. **Real-time monitoring**
   - Live UA Map för breaking events
   - Twitter/X trending för lokal hashtags
   - Flight Radar för flygaktivitet
   - Webcams för live-bilder

2. **Crowd-sourced verification**
   - Korrelera multipla ögonvittneskonton
   - Använd geolokalisering för verifiering
   - Skapa tidslinje från olika källor

3. **Infrastrukturanalys**
   - Före/efter-satellitbilder
   - Skadeuppskattningar
   - Tillgänglighetsanalys för hjälpinsatser

## Verktygsspecifika Guides

### Google Earth Pro - Avancerad Användning

**Historisk analys:**
1. Öppna Historical Imagery (klocksymbolen)
2. Scrolla genom tidslinjen
3. Jämför infrastrukturförändringar
4. Dokumentera med screenshots inkl. datum

**Mätverktyg:**
- Linjemätning för avstånd
- Polygon för areor
- 3D-mätning för höjder
- Path för rutter

**Layer-användning:**
- Aktivera gränser och platser
- Vägar och vägnummer
- 3D-byggnader
- Foton från användare

### Overpass Turbo - Query-exempel

```
// Hitta alla apotek i område
[out:json];
area[name="Stockholm"]->.a;
node[amenity=pharmacy](area.a);
out;

// Hitta alla bensinmackar inom radie
[out:json];
node(around:5000, 59.3293, 18.0686)[amenity=fuel];
out;

// Hitta alla banker i stad
[out:json];
area[name="Göteborg"]->.a;
(
  node[amenity=bank](area.a);
  way[amenity=bank](area.a);
);
out center;

// Hitta alla kameror
[out:json];
node[man_made=surveillance];
out;
```

### ExifTool - Praktiska Kommandon

```bash
# Grundläggande extraktion
exiftool image.jpg

# Extrahera all GPS-data
exiftool -gps:all -a image.jpg

# Ta bort all metadata
exiftool -all= image.jpg

# Kopiera metadata från en bild till en annan
exiftool -TagsFromFile source.jpg target.jpg

# Hitta alla bilder från specifik kamera
exiftool -if '$Make eq "Canon"' -r directory/

# Extrahera datum och skapa rapport
exiftool -csv -r -DateTimeOriginal -FileName directory/ > report.csv

# Kontrollera om bild är redigerad
exiftool -Software -History image.jpg
```

## Kontinuerlig Utveckling

### Håll dig Uppdaterad

**Källor för OSINT-nyheter:**
- Bellingcat (https://www.bellingcat.com/)
- OSINT Curious (https://osintcurio.us/)
- Sector035 (https://sector035.nl/)
- IntelTechniques by Michael Bazzell (https://inteltechniques.com/)
- DutchOSINTGuy blog och newsletter

**Träning och Övning:**
- Säkerställ regelbunden träning av verktyg
- Testa nya verktyg på kända cases först
- Delta i OSINT-communities online
- Genomför "table-top exercises" med kollegor
- Dokumentera lessons learned från varje case

**Verktygsunderhåll:**
- Håll en aktiv lista över fungerande verktyg
- Testa verktyg kvartalsvis
- Identifiera ersättare när verktyg slutar fungera
- Bidra med feedback till verktygskapare

## Slutord

OSINT är en ständigt utvecklande disciplin som kräver både teknisk kompetens och analytisk skärpa. Framgång inom OSINT kommer från:

1. **Systematik** - Följ etablerade processer
2. **Källkritik** - Verifiera alltid, lita aldrig blint
3. **Transparens** - Dokumentera metoder och osäkerhet
4. **Etik** - Respektera lagar och personlig integritet
5. **Lärande** - Utvecklas kontinuerligt med fältet

Använd denna skill som ett levande dokument. Uppdatera med nya verktyg, metoder och lärdomar från praktisk erfarenhet.

---

**Version:** 1.0  
**Senast uppdaterad:** 2024  
**Skapad för:** Länsstyrelsen Västra Götaland  
**Omfattning:** OSINT metodologi och verktyg för myndighetsbruk
