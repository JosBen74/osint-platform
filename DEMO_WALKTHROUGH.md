# 🎬 Demo Walkthrough - OSINT Platform

## Fullständig genomgång av applikationen

### Öppna applikationen

1. Öppna din webbläsare (Chrome, Firefox, Edge)
2. Navigera till: **http://localhost:8501**
3. Du ser nu startsidan

### Demo-scenario: "Företagsanalys Göteborg"

Låt oss skapa ett komplett OSINT-projekt steg för steg.

---

## Steg 1: Projektstart

**Vad du ser:**
- Wizard progress bar längst upp (Steg 1 är blått/aktivt)
- Formulär för projektinformation

**Vad du gör:**
1. **Projektnamn:** `Företagsanalys Göteborg 2024`
2. **Analytiker:** `[Ditt namn]`
3. **Ärendenummer:** `LST-2024-001` (valfritt)
4. **Taggar:** `företag, göteborg, näringslivsdatabas`
5. **Projektbeskrivning:**
   ```
   Kartläggning av stora privata arbetsgivare i Göteborg kommun
   för att förstå näringslivsstrukturen. Fokus på företag med
   fler än 50 anställda.
   ```

6. Klicka **"Skapa projekt och fortsätt"**

**Resultat:**
- ✅ Grön success-notifikation: "Projekt 'Företagsanalys Göteborg 2024' skapat!"
- Sidebar uppdateras med "Aktivt projekt"
- Wizard går vidare till Steg 2

---

## Steg 2: Analysområde

**Vad du ser:**
- Progress bar: Steg 1 ✅, Steg 2 🔵 (aktiv)
- Info-box med projektnamn
- Två kolumner: "Typ av analys" och "Temporal avgränsning"

**Vad du gör:**

### Vänster kolumn:
1. **Välj analysområde:**
   - Dropdown: Välj `Företags- och ekonomisk analys`

2. **Geografisk avgränsning:**
   - Dropdown: Välj `Kommun`
   - Kommunkod: Skriv `1480` (Göteborg)

### Höger kolumn:
3. **Tidsperiod:**
   - Välj: ● `Aktuell situation`

4. Klicka **"Nästa steg →"**

**Resultat:**
- Analysområde och geografisk avgränsning sparas
- Wizard går till Steg 3

---

## Steg 3: Informationsbehov (PIR)

**Vad du ser:**
- Progress bar: Steg 1-2 ✅, Steg 3 🔵
- Stort formulär för PIR

**Vad du gör:**

1. **Primär frågeställning:**
   ```
   Vilka är de 20 största privata arbetsgivarna i Göteborg kommun
   och inom vilka branscher är de verksamma?
   ```

2. **Antal sekundära frågor:**
   - Välj: `3` från dropdown

3. **Sekundär fråga 1:**
   ```
   Hur har antalet anställda utvecklats de senaste 5 åren
   för de största företagen?
   ```

4. **Sekundär fråga 2:**
   ```
   Vilka geografiska områden inom Göteborg har högst
   koncentration av stora arbetsgivare?
   ```

5. **Sekundär fråga 3:**
   ```
   Finns det trender inom specifika branscher som är värda
   att uppmärksamma?
   ```

6. **Tidsram:**
   ```
   2019-2024
   ```

7. **Uteslutningar:**
   ```
   Offentlig sektor, ideella organisationer, mikroföretag (<10 anställda)
   ```

8. Klicka **"Spara och fortsätt →"**

**Resultat:**
- ✅ "Informationsbehov definierat!"
- Projektstatus ändras till "insamling"
- Wizard går till Steg 4

---

## Steg 4: Källidentifiering

**Vad du ser:**
- Progress bar: Steg 1-3 ✅, Steg 4 🔵
- Expanderbar sektion med ditt PIR
- Stor blå knapp: "🤖 Be AI föreslå källor"
- Manuellt tillägg av källor

**Vad du gör:**

### Med AI (kräver API-nyckel):
1. Klicka **"🤖 Be AI föreslå källor"**
2. Vänta medan AI analyserar (~5-10 sekunder)
3. Se AI:s förslag kategoriserade i:
   - 📁 Offentliga register
   - 📱 Social media
   - 📰 Nyhetsmedier
   - 🗺️ Geospatial data

**AI kommer föreslå (exempel):**
```
📁 Offentliga register:
  ✓ SCB API - Näringslivsstatistik
    Tillförlitlighet: A

  ✓ Bolagsverket - Företagsinformation
    Tillförlitlighet: A

  ✓ Allabolag.se - Företagsdata
    Tillförlitlighet: B

📰 Nyhetsmedier:
  ✓ Göteborgs-Posten - Lokala företagsnyheter
    Tillförlitlighet: B
```

### Manuellt tillägg:
4. Lägg till egen källa:
   - Källnamn: `LinkedIn - Företagsprofiler`
   - Typ: `Social Media`
   - Klicka **"Lägg till källa"**

### Granska valda källor:
5. Se listan "Valda källor":
   ```
   - SCB API                    [🗑️]
   - Bolagsverket              [🗑️]
   - Allabolag.se              [🗑️]
   - LinkedIn - Företagsprofiler [🗑️]
   ```

6. Klicka **"Nästa steg →"**

**Resultat:**
- Källorna sparas i projektet
- Wizard går till Steg 5

---

## Steg 5: Datainsamling

**Vad du ser:**
- Progress bar: Steg 1-4 ✅, Steg 5 🔵
- Lista över dina valda källor
- Info-box: "Denna funktion är under utveckling"
- Beskrivning av kommande funktioner

**Vad du gör:**
1. Läs igenom listan över kommande funktioner:
   - 🔄 Automatisk datainsamling från API:er
   - 🌐 Webskrapning
   - 📱 Social media-övervakning
   - etc.

2. Klicka **"Nästa steg →"**

**Resultat:**
- Wizard går till Steg 6 (kommer visa "Under utveckling")

---

## Steg 6-8: Under utveckling

**Vad du ser:**
- 🚧 Info-meddelande: "Steg 6-8 under utveckling"
- Text: "Källbedömning, analys och rapportering implementeras i nästa fas"
- Tillbaka-knapp

**Vad detta innebär:**
Dessa steg kommer att innehålla:
- **Steg 6:** AI-assisterad källbedömning (A-F / 1-6)
- **Steg 7:** Strukturerad analys med SAT-metoder
- **Steg 8:** Rapportgenerering med export till PDF/Word

---

## Sidebar-funktioner

### Under hela sessionen:

**Aktivt projekt-box:**
```
Aktivt projekt
**Företagsanalys Göteborg 2024**
Status: insamling

[📁 Avsluta projekt]
```

**Tidigare projekt:**
```
Tidigare projekt
📋 Företagsanalys Göteborg 2024
```

### Avsluta projekt:
1. Klicka **"📁 Avsluta projekt"**
2. Wizarden återställs till startsidan
3. Projektet sparas i listan "Tidigare projekt"

---

## Testa olika scenarios

### Scenario 2: SOCMINT-analys
```
Projektnamn: Social Media Klimatdebatt VG
Analysområde: SOCMINT - Social Media Intelligence
Geografiskt: Län 14 (Västra Götaland)
PIR: "Hur diskuteras klimatfrågor i sociala medier i Västra Götaland?"
```

### Scenario 3: Geospatial analys
```
Projektnamn: Infrastrukturanalys Göteborg
Analysområde: GEOINT - Geospatial Intelligence
Geografiskt: Kommun 1480
PIR: "Var finns koncentrationer av industrianläggningar i Göteborg?"
```

---

## Tips för bästa upplevelsen

### Do's ✅
- Fyll i alla obligatoriska fält (markerade med *)
- Var specifik i dina PIR-frågor
- Testa AI-assistenten (om du har API-nyckel)
- Använd Tillbaka-knappen för att ändra tidigare steg
- Skapa flera projekt för att testa olika scenarios

### Don'ts ❌
- Klicka inte "Nästa" utan att fylla i required fields
- Skapa inte för generella PIR (var konkret!)
- Glöm inte att avsluta projekt när du är klar med testning

---

## Felsökning under demo

### "ANTHROPIC_API_KEY saknas"
**Lösning:** AI-funktioner kräver API-nyckel. Du kan:
1. Hoppa över AI-förslag
2. Lägga till källor manuellt
3. Sätta API-nyckel (se QUICKSTART.md)

### Streamlit reloadar sidan
**Normal beteende:** När du klickar knappar uppdateras sidan.
Session state sparar ditt projekt.

### "Certain fields are required"
**Lösning:** Fyll i alla fält markerade med * (asterisk)

---

## Efter demon

### Vad fungerar:
✅ Alla steg 1-4 är fullt funktionella
✅ Projektsparning i session
✅ Navigation fram/tillbaka
✅ AI-integration (med API-nyckel)

### Nästa att bygga:
🚧 Datainsamlare (Steg 5)
🚧 Källbedömning (Steg 6)
🚧 Analys (Steg 7)
🚧 Rapportering (Steg 8)

---

**Grattis! Du har nu gått igenom en komplett demo av OSINT Platform! 🎉**

För att starta om och skapa ett nytt projekt, klicka "Avsluta projekt" i sidebar.
